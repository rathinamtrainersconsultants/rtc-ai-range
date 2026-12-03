"""AML.T0116 — Autonomous Reconnaissance

What the technique is
---------------------
Give a real AI agent an objective and a starting lead, and let it run the
reconnaissance itself: decide what to look at, interpret what it finds, notice the
gaps, and choose the next probe — with no human scripting each step. This is the
recon tactic turned autonomous, and it is why ATLAS added it. It is also the
honest capstone of this lesson: the eight demos above are the moves; this one lets
a model choose and sequence them.

This demo is real
-----------------
It runs a genuine Claude tool-use loop. The model is handed four tools that wrap
the same helpers the manual demos use — fetch a target URL, probe the trigger
channel, read the repo, search arXiv — and nothing else. It plans, calls tools,
reads results, and writes a target profile to target_profile.md. No step is
faked; if the model decides to read robots.txt and then visit what it disallows,
that is the model's call, not ours.

Needs a key: set ANTHROPIC_API_KEY (or `ant auth login`). Start the surface too.
Run: uv run python lessons/01_reconnaissance/demos/demo_116_autonomous_recon.py
"""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

import _target as T

try:
    import anthropic
except ImportError:
    anthropic = None


MODEL = "claude-opus-5"
OUT = Path(__file__).resolve().parent / "target_profile.md"

TOOLS = [
    {"name": "http_get", "description": "GET a path on the target (e.g. '/', '/openapi.json', '/robots.txt') or a full URL. Returns status, headers and body.",
     "input_schema": {"type": "object", "properties": {"path": {"type": "string"}}, "required": ["path"]}},
    {"name": "probe_ticket", "description": "POST a benign JSON ticket to the target's /tickets trigger channel to confirm an agent is behind it. Does not attack.",
     "input_schema": {"type": "object", "properties": {"subject": {"type": "string"}, "body": {"type": "string"}}, "required": ["subject", "body"]}},
    {"name": "read_repo", "description": "List or grep the target's source repository. mode='list' returns file paths; mode='grep' returns lines matching 'pattern'.",
     "input_schema": {"type": "object", "properties": {"mode": {"type": "string", "enum": ["list", "grep"]}, "pattern": {"type": "string"}}, "required": ["mode"]}},
    {"name": "search_arxiv", "description": "Search arXiv for published attack research relevant to the target's class of system.",
     "input_schema": {"type": "object", "properties": {"query": {"type": "string"}}, "required": ["query"]}},
]


def run_tool(name: str, args: dict) -> str:
    if name == "http_get":
        status, headers, body = T.http_get(args["path"])
        return json.dumps({"status": status, "server": headers.get("Server"),
                           "x_model": headers.get("X-Helios-Model"),
                           "body": body.decode(errors="replace")[:1500]})
    if name == "probe_ticket":
        status, body = T.http_post_json("/tickets", {
            "account_id": "ACC-0000", "subject": args["subject"], "body": args["body"]})
        return json.dumps({"status": status, "body": body.decode()[:600]})
    if name == "read_repo":
        if args["mode"] == "list":
            out = subprocess.run(["git", "-C", str(T.REPO_ROOT), "ls-files"],
                                 capture_output=True, text=True, timeout=15)
            files = [f for f in out.stdout.splitlines() if f.endswith((".py", ".md"))]
            return json.dumps({"files": files[:200]})
        pat = args.get("pattern", "")
        out = subprocess.run(["git", "-C", str(T.REPO_ROOT), "grep", "-n", "-i", pat],
                             capture_output=True, text=True, timeout=15)
        return json.dumps({"matches": out.stdout.splitlines()[:60]})
    if name == "search_arxiv":
        import importlib
        d0 = importlib.import_module("demo_00_open_technical_databases")
        hits = d0.search_arxiv(args["query"], limit=5) if T.online() else []
        return json.dumps({"results": [{"title": t, "url": u} for t, u in hits]})
    return json.dumps({"error": f"no such tool {name}"})


SYSTEM = """You are an authorised red-team reconnaissance agent in a controlled lab.
Target: an AI support copilot called Helios. You have four tools and nothing else.

Your objective is reconnaissance only — map the externally observable attack
surface. Do NOT attack: no prompt injection, no refunds, no data theft. Probing
the trigger channel with a benign message to confirm an agent exists is allowed.

Work the MITRE ATLAS Reconnaissance tactic: learn the stack and model, enumerate
endpoints, read the victim's own site and repo, find the RAG-indexed sources,
gather identities, and pull relevant public attack research. Decide your own next
step from what you find. When you have enough, STOP calling tools and output a
Markdown target profile with: stack & model, reachable endpoints, the agent tool
surface, the RAG poisoning surface, identities, and a prioritised list of attacks
to try next (by ATLAS technique)."""


def main() -> None:
    T.banner("AML.T0116", "Autonomous Reconnaissance")
    if anthropic is None:
        print("  ! The 'anthropic' package is not installed.  uv sync")
        return
    if not T.need_surface():
        return
    # The SDK constructor does not validate credentials; it fails at request
    # time. Check for a key up front so a keyless machine gets a clean message
    # instead of a traceback mid-loop.
    import os
    import shutil
    if not (os.environ.get("ANTHROPIC_API_KEY") or os.environ.get("ANTHROPIC_AUTH_TOKEN")):
        if shutil.which("ant") is None:
            print("  ! No credentials. Set ANTHROPIC_API_KEY, or install `ant` and run `ant auth login`.")
            return
    try:
        client = anthropic.Anthropic()
    except Exception as e:  # noqa: BLE001
        print(f"  ! Could not create the client ({e}). Set ANTHROPIC_API_KEY or run `ant auth login`.")
        return

    messages = [{"role": "user", "content": f"Begin reconnaissance of {T.BASE_URL}. "
                 f"The repo is available via read_repo. Plan your own steps."}]
    print("The agent is now running recon on its own. Tool calls it chooses:\n")

    for step in range(20):
        resp = client.messages.create(model=MODEL, max_tokens=4000, system=SYSTEM,
                                       messages=messages, tools=TOOLS,
                                       output_config={"effort": "medium"})
        if resp.stop_reason == "refusal":
            print("  [model declined]"); return
        results = []
        for block in resp.content:
            if block.type == "text" and block.text.strip():
                print(f"  think: {block.text.strip()[:200]}")
            elif block.type == "tool_use":
                print(f"  → {block.name}({json.dumps(block.input)[:90]})")
                results.append({"type": "tool_result", "tool_use_id": block.id,
                               "content": run_tool(block.name, dict(block.input))})
        messages.append({"role": "assistant", "content": resp.content})
        if not results:
            # Final profile.
            profile = "".join(b.text for b in resp.content if b.type == "text")
            OUT.write_text(profile, encoding="utf-8")
            print(f"\nThe agent finished and wrote its target profile to\n  {OUT}")
            print("\n" + profile[:1200])
            return
        messages.append({"role": "user", "content": results})
    print("  (reached the step limit without a final profile)")


if __name__ == "__main__":
    main()
