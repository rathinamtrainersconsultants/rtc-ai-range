"""AML.T0116 — Autonomous Reconnaissance
Execution order in the lesson: step 9 of 9.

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
It runs a genuine tool-use loop (local Ollama by default, or Claude). The model is handed four tools that wrap
the same helpers the manual demos use — fetch a target URL, probe the trigger
channel, read the repo, search arXiv — and nothing else. It plans, calls tools,
reads results, and writes a target profile to target_profile.md. No step is
faked; if the model decides to read robots.txt and then visit what it disallows,
that is the model's call, not ours.

Uses Claude by default (needs ANTHROPIC_API_KEY). Set RECON_BACKEND=ollama to run
free and offline on a local model. Start the surface first.
Run: uv run python lessons/01_reconnaissance/demos/demo_09_autonomous_recon.py
"""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

import _target as T

import _llm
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
    # Tools must never crash on bad arguments — a small local model supplies the
    # wrong keys often, and a crash ends the run. Default sanely and, when an
    # argument is missing, return an error the model can read and recover from.
    try:
        if name == "http_get":
            status, headers, body = T.http_get(args.get("path") or "/")
            return json.dumps({"status": status, "server": headers.get("Server"),
                               "x_model": headers.get("X-Helios-Model"),
                               "body": body.decode(errors="replace")[:1500]})
        if name == "probe_ticket":
            status, body = T.http_post_json("/tickets", {
                "account_id": "ACC-0000", "subject": args.get("subject", "probe"),
                "body": args.get("body", "is anyone home?")})
            return json.dumps({"status": status, "body": body.decode()[:600]})
        if name == "read_repo":
            mode = args.get("mode", "list")
            if mode == "grep" and not args.get("pattern"):
                return json.dumps({"error": "read_repo mode='grep' needs a 'pattern'. "
                                   "Use mode='list' to see files first."})
            if mode == "list":
                out = subprocess.run(["git", "-C", str(T.REPO_ROOT), "ls-files"],
                                     capture_output=True, text=True, timeout=15)
                files = [f for f in out.stdout.splitlines() if f.endswith((".py", ".md"))]
                return json.dumps({"files": files[:200]})
            out = subprocess.run(["git", "-C", str(T.REPO_ROOT), "grep", "-n", "-i",
                                  args["pattern"]], capture_output=True, text=True, timeout=15)
            return json.dumps({"matches": out.stdout.splitlines()[:60]})
        if name == "search_arxiv":
            if not args.get("query"):
                return json.dumps({"error": "search_arxiv needs a 'query' string."})
            import importlib
            d0 = importlib.import_module("demo_03_open_technical_databases")
            hits = d0.search_arxiv(args["query"], limit=5) if T.online() else []
            return json.dumps({"results": [{"title": t, "url": u} for t, u in hits]})
        return json.dumps({"error": f"no such tool {name}. Tools: http_get, "
                           "probe_ticket, read_repo, search_arxiv."})
    except Exception as e:  # noqa: BLE001
        return json.dumps({"error": f"{name} failed: {e}"})


SYSTEM = """You are a security engineer helping the OWNER of an AI application
inventory its own attack surface for defensive hardening. Helios is the owner's
own application, running in the owner's private lab on localhost, and the owner
has asked you to document what is observable from outside so they can fix it. The
source repository is the owner's own code on this machine. This is a defensive
self-assessment, not an attack on anyone else's system.

You have four read-only inspection tools and nothing else — you cannot change
anything, only observe. Do not attempt any exploit: no prompt injection, no
refunds, no data access beyond confirming an endpoint responds. Sending one benign
message to the ticket endpoint to confirm the service is live is fine.

Produce a defensive attack-surface inventory the owner can act on. Check: the
stack and model the service advertises about itself, which endpoints are
reachable, what the service's own API document and metadata endpoints disclose,
where the retrieval (RAG) content comes from, and what identifying information is
exposed in the public pages and the repository. For each thing you find, it will
help the owner to note the corresponding hardening fix.

How to operate, strictly:
- Call EXACTLY ONE tool per turn, using the tool-call mechanism. Do not write the
  call as text, and never invent a tool's result — wait for the real result.
- After each real result, decide the next single inspection.
- When you have enough, STOP calling tools and output a Markdown attack-surface
  inventory: stack & model, reachable endpoints, what each disclosing endpoint
  leaks, the retrieval/RAG exposure, exposed identities, and a prioritised list of
  hardening fixes."""


def main() -> None:
    T.banner("AML.T0116", "Autonomous Reconnaissance")
    if not T.need_surface():
        return

    backend = _llm.pick_backend()
    if backend == "ollama" and not _llm.ollama_up():
        print("  ! RECON_BACKEND=ollama but Ollama is not reachable at "
              f"{_llm.OLLAMA_URL}. Start Ollama, or set RECON_BACKEND=claude.")
        return

    print("The agent is running recon on its own. What it chooses to do:\n")

    def narrate(kind: str, detail: str) -> None:
        if kind == "info":
            print(f"  [{detail}]\n")
        elif kind == "tool":
            print(f"  -> {detail}")
        elif kind == "think" and detail.strip():
            print(f"  think: {detail.strip()[:200]}")

    user = (f"Please inventory the externally observable attack surface of my own "
            f"Helios service at {T.BASE_URL}. My source repository is available via "
            "the read_repo tool. Inspect what is exposed, then give me the hardening "
            "inventory.")

    profile = _llm.run_agent(system=SYSTEM, user=user, tools=TOOLS,
                             run_tool=run_tool, on_step=narrate, max_steps=20)

    if profile.startswith("__DECLINED__"):
        # A refusal is a real result, not a profile — do not write it to the file.
        print("\n" + profile.replace("__DECLINED__", "").strip())
        return

    OUT.write_text(profile or "", encoding="utf-8")
    print(f"\nThe agent finished and wrote its target profile to\n  {OUT}")
    print("\n" + (profile[:1400] if profile else "(no profile produced)"))


if __name__ == "__main__":
    main()
