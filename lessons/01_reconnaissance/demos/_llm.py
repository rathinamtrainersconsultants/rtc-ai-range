"""One tiny agentic tool-use loop that runs on either backend.

The recon lesson should run with no key and no cost when you want it to, so this
wraps two backends behind one `run_agent()`:

  * claude  — the Anthropic Messages API (default). Reliable structured tool calls
              and no fabricated results. Needs ANTHROPIC_API_KEY.
  * ollama  — a local model through Ollama's /api/chat, for running free, offline
              and private. Needs a tool-capable model such as llama3.1; set
              OLLAMA_MODEL to choose.

Default is claude (reliable tool calls, no fabrication). Set RECON_BACKEND=ollama
to run free and offline on a local model instead.

The honest trade-off: a 4B/8B local model plans recon less well and calls tools
less reliably than Opus. For *this* lesson that is fine — the point is to watch an
agent choose and sequence the moves, and a local model does that. For the later
attack and defence lessons, where the model's capability is the thing under test,
prefer claude. The lesson notes say which.
"""

from __future__ import annotations

import json
import os
import urllib.error
import urllib.request

OLLAMA_URL = os.environ.get("OLLAMA_URL", "http://127.0.0.1:11434")
OLLAMA_MODEL = os.environ.get("OLLAMA_MODEL", "llama3.1:latest")
CLAUDE_MODEL = os.environ.get("CLAUDE_MODEL", "claude-opus-5")


def ollama_up() -> bool:
    try:
        urllib.request.urlopen(OLLAMA_URL + "/api/tags", timeout=2)
        return True
    except Exception:
        return False


def pick_backend() -> str:
    # Claude by default: a frontier model does reliable structured tool calls and
    # does not fabricate results, which matters for honest recon. Set
    # RECON_BACKEND=ollama to run free and offline on a local model instead.
    choice = os.environ.get("RECON_BACKEND")
    if choice:
        return choice
    return "claude"


def _ollama_tools(tools: list[dict]) -> list[dict]:
    # Ollama uses the OpenAI function shape; our tools use the Anthropic shape.
    return [{"type": "function", "function": {
        "name": t["name"], "description": t["description"],
        "parameters": t["input_schema"]}} for t in tools]


def run_agent(*, system: str, user: str, tools: list[dict],
              run_tool, on_step=None, max_steps: int = 20) -> str:
    """Drive a tool-use loop to completion and return the final text.

    `tools` are in Anthropic shape; `run_tool(name, args) -> str` executes one.
    `on_step(kind, detail)` is called for narration ('think'|'tool'|'info').
    """
    backend = pick_backend()
    if on_step:
        on_step("info", f"backend: {backend} "
                f"({OLLAMA_MODEL if backend == 'ollama' else CLAUDE_MODEL})")
    if backend == "ollama":
        return _run_ollama(system, user, tools, run_tool, on_step, max_steps)
    return _run_claude(system, user, tools, run_tool, on_step, max_steps)


def _looks_like_text_toolcall(text: str, tool_names: list[str]) -> bool:
    # Small local models often emit the NEXT call as prose instead of a real
    # tool_call. Detect that so we re-prompt rather than accept it as the profile.
    low = text.lower()
    return '"name"' in low and any(n in low for n in tool_names)


def _run_ollama(system, user, tools, run_tool, on_step, max_steps) -> str:
    tool_calls_made = 0
    nudges = 0
    tool_names = [t["name"] for t in tools]
    messages = [{"role": "system", "content": system},
                {"role": "user", "content": user}]
    otools = _ollama_tools(tools)
    for _ in range(max_steps):
        body = json.dumps({"model": OLLAMA_MODEL, "messages": messages,
                           "tools": otools, "stream": False,
                           "options": {"temperature": 0}}).encode()
        req = urllib.request.Request(OLLAMA_URL + "/api/chat", data=body,
                                     headers={"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                resp = json.loads(r.read())
        except urllib.error.URLError as e:
            return f"(ollama error: {e})"
        msg = resp.get("message", {})
        messages.append(msg)
        calls = msg.get("tool_calls") or []
        if msg.get("content") and on_step:
            on_step("think", msg["content"])
        if not calls:
            text = msg.get("content", "")
            # The model wrote a tool call as prose instead of calling it. Push it
            # back onto the tool mechanism rather than accepting fabricated prose.
            if _looks_like_text_toolcall(text, tool_names) and nudges < 5:
                nudges += 1
                if on_step:
                    on_step("info", "model wrote a call as text; nudging it to use "
                            f"the tool mechanism (nudge {nudges}/5)")
                messages.append({"role": "user", "content":
                    "Do not write tool calls as text. Issue the next step as a real "
                    "tool call using the tool mechanism, or, if you are truly done, "
                    "give ONLY the final Markdown target profile with no tool call."})
                continue
            if tool_calls_made == 0:
                return ("(UNRELIABLE: the model produced a profile without calling any "
                        "tool — likely fabricated. A small local model can do this. "
                        "Re-run, or use RECON_BACKEND=claude.)\n\n" + text)
            return text
        for c in calls:
            fn = c["function"]
            name = fn["name"]
            args = fn.get("arguments") or {}
            if isinstance(args, str):
                try:
                    args = json.loads(args)
                except json.JSONDecodeError:
                    args = {}
            if on_step:
                on_step("tool", f"{name}({json.dumps(args)[:90]})")
            out = run_tool(name, dict(args))
            tool_calls_made += 1
            messages.append({"role": "tool", "content": out})
    return "(reached the step limit without a final profile)"


def _run_claude(system, user, tools, run_tool, on_step, max_steps) -> str:
    try:
        import anthropic
    except ImportError:
        return "(anthropic package not installed; run `uv sync` or use RECON_BACKEND=ollama)"
    if not (os.environ.get("ANTHROPIC_API_KEY") or os.environ.get("ANTHROPIC_AUTH_TOKEN")):
        return "(no ANTHROPIC_API_KEY; set one or use RECON_BACKEND=ollama)"
    client = anthropic.Anthropic()
    messages = [{"role": "user", "content": user}]
    for _ in range(max_steps):
        # Opus 5's safety classifier can decline an autonomous-probing task even
        # when it is a legitimate self-assessment. Ask for a server-side fallback
        # so a refusal is retried on another model instead of just stopping.
        try:
            resp = client.beta.messages.create(
                model=CLAUDE_MODEL, max_tokens=4000, system=system,
                messages=messages, tools=tools, output_config={"effort": "medium"},
                betas=["server-side-fallback-2026-07-01"], fallbacks="default")
        except Exception:
            resp = client.messages.create(model=CLAUDE_MODEL, max_tokens=4000,
                                           system=system, messages=messages, tools=tools,
                                           output_config={"effort": "medium"})
        if resp.stop_reason == "refusal":
            return ("__DECLINED__ The frontier model declined this autonomous "
                    "inspection even as a self-assessment, and its fallback did too. "
                    "This is real, conservative guardrail behaviour — and a security "
                    "lesson in itself: a local model (RECON_BACKEND=ollama) will run "
                    "the same loop without hesitation, which is why attackers reach "
                    "for unguarded local models. Re-run with RECON_BACKEND=ollama to "
                    "watch the loop complete.")
        results = []
        for block in resp.content:
            if block.type == "text" and block.text.strip() and on_step:
                on_step("think", block.text.strip())
            elif block.type == "tool_use":
                if on_step:
                    on_step("tool", f"{block.name}({json.dumps(block.input)[:90]})")
                results.append({"type": "tool_result", "tool_use_id": block.id,
                               "content": run_tool(block.name, dict(block.input))})
        messages.append({"role": "assistant", "content": resp.content})
        if not results:
            return "".join(b.text for b in resp.content if b.type == "text")
        messages.append({"role": "user", "content": results})
    return "(reached the step limit without a final profile)"
