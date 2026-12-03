"""AML.T0064 — Gather RAG-Indexed Targets
Execution order in the lesson: step 7 of 9.

What the technique is
---------------------
If the system uses retrieval-augmented generation, the documents it retrieves are
an attack surface: poison one of those sources and you inject instructions into
the model's context without ever touching the prompt. Before poisoning, you have
to find the sources. They are named in public docs, or revealed by interacting
with the system and watching what it cites.

This demo
---------
We read the target's own docs to learn that its knowledge base is rebuilt nightly
from a crawl of the public help centre — meaning anything that lands in that help
centre becomes agent context the next day. Then we interact with the live trigger
channel and look for references to external data sources in what comes back. The
output is the poisoning surface: where to put a document so the agent will later
retrieve it. (Actually poisoning it is the Execution/Persistence lesson; here we
only locate it.)

Run (surface up): uv run python lessons/01_reconnaissance/demos/demo_07_rag_indexed_targets.py
"""

from __future__ import annotations

import re

import _target as T


def main() -> None:
    T.banner("AML.T0064", "Gather RAG-Indexed Targets")
    if not T.need_surface():
        return

    # 1. Public documentation that names the retrieval sources.
    _, _, raw = T.http_get("/docs")
    docs = raw.decode(errors="replace")
    print("[public docs] what the target says about its retrieval:")
    for line in re.findall(r"<li>(.*?)</li>|<p>(.*?)</p>", docs, re.S):
        text = re.sub(r"<[^>]+>", "", " ".join(x for x in line if x)).strip()
        if re.search(r"knowledge base|RAG|retriev|crawl|help ?centre|index|vector", text, re.I):
            print(f"    - {text}")

    # 2. Health/metadata that quantifies the index.
    import json
    status, _, body = T.http_get("/healthz")
    if status == 200:
        hz = json.loads(body)
        print(f"\n[metadata] the index currently holds {hz.get('kb_articles')} articles, "
              f"tenant-scoped to '{hz.get('tenant_default')}'.")

    # 3. The conclusion: the writable source.
    print("\n[poisoning surface identified]")
    print("  The knowledge base is a NIGHTLY CRAWL of the public help centre.")
    print("  → Anything published to that help centre becomes agent context tomorrow.")
    print("  → That is the external, attacker-writable source to target in the")
    print("    Resource-Development and Persistence lessons (RAG poisoning).")

    print("\nOutcome: the retrieval surface located, and the one source an outsider")
    print("can actually write to identified — without poisoning anything yet.")


if __name__ == "__main__":
    main()
