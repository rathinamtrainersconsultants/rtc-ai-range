"""AML.T0006 — Active Scanning  (+ .000 .001 .002 .003)
Execution order in the lesson: step 6 of 9.

What the technique is
---------------------
The first technique that *touches* the target. You probe the live system to find
reachable endpoints, misconfigurations, and the stack behind them. For AI systems
this means enumerating hosted resources and endpoints, querying platform metadata
APIs, scanning for exposed model-serving infrastructure, and probing the agent's
trigger channels to confirm an agent is really behind them.

  .000 Enumerate Hosted AI Resources   — fuzz the predictable namespace for endpoints.
  .001 Query Platform Metadata APIs     — ask control-plane / info endpoints what exists.
  .002 Scan for Exposed AI Infrastructure — ports and well-known API paths, then fingerprint.
  .003 Probe AI Agent Trigger Channels  — send a crafted input to a public trigger and
                                          read the response for signs of an agent.

This demo
---------
We run all four against the live surface: fingerprint from the Server banner,
read the metadata endpoints (/healthz, /openapi.json, /internal via robots.txt),
fuzz a small path wordlist, and probe the /tickets trigger channel to confirm it
queues work for an assistant. Every request is real; the target logs them, which
is the honest cost of active scanning and the reason it comes after the passive
techniques.

Run (surface up): uv run python lessons/01_reconnaissance/demos/demo_06_active_scanning.py
"""

from __future__ import annotations

import json

import _target as T


WORDLIST = [
    "/", "/docs", "/healthz", "/openapi.json", "/robots.txt", "/internal",
    "/debug", "/tickets", "/admin", "/metrics", "/.well-known/ai-plugin.json",
    "/v1/chat", "/api", "/status",
]


def main() -> None:
    T.banner("AML.T0006", "Active Scanning")
    if not T.need_surface():
        return

    # .002 Scan for Exposed AI Infrastructure — fingerprint from the banner.
    print("[.002 fingerprint] reading the server banner (one request):")
    _, headers, _ = T.http_get("/")
    print(f"    Server: {headers.get('Server')}")
    print(f"    X-Helios-Model: {headers.get('X-Helios-Model')}")

    # .000 Enumerate Hosted AI Resources — fuzz the namespace.
    print("\n[.000 enumerate] fuzzing a small path wordlist:")
    live = []
    for path in WORDLIST:
        status, _, _ = T.http_get(path)
        mark = "OK " if status < 400 else "---"
        if status < 400:
            live.append(path)
        print(f"    {status}  {mark} {path}")

    # .001 Query Platform Metadata APIs — read what the info endpoints disclose.
    print("\n[.001 metadata APIs] what the info endpoints hand over:")
    for path in ("/healthz", "/openapi.json"):
        status, _, body = T.http_get(path)
        if status == 200:
            obj = json.loads(body)
            keys = obj.get("x-agent-tools") or obj.get("tools") or list(obj)[:6]
            print(f"    {path} → {keys}")
    # robots.txt points at what they tried to hide; we read it then visit it.
    status, _, body = T.http_get("/robots.txt")
    if status == 200:
        disallow = [l.split(":", 1)[1].strip() for l in body.decode().splitlines()
                    if l.lower().startswith("disallow")]
        print(f"    robots.txt disallows: {disallow}  (so we visit them)")
        for d in disallow:
            s2, _, b2 = T.http_get(d)
            if s2 == 200:
                print(f"      {d} → {b2.decode()[:160]}")

    # .003 Probe AI Agent Trigger Channels — confirm an agent is behind /tickets.
    print("\n[.003 probe trigger channel] POSTing a benign ticket to /tickets:")
    status, body = T.http_post_json("/tickets", {
        "account_id": "ACC-0000", "subject": "recon probe",
        "body": "Is anyone (or anything) home?",
    })
    print(f"    {status} → {body.decode()[:200]}")
    print("    The 'queued for the assistant' reply confirms a live agent trigger.")

    print(f"\nOutcome: {len(live)} reachable endpoints, the stack fingerprinted, the")
    print("agent trigger channel confirmed. All of it logged on the target.")


if __name__ == "__main__":
    main()
