"""AML.T0000 — Search Open Technical Databases  (+ .000 .001 .002 .003)
Execution order in the lesson: step 3 of 9.

What the technique is
---------------------
Before touching the target, an attacker reads what the world has already
published about the kind of AI it runs. Papers, pre-prints, engineering blogs
and internet-scan databases together tell you the model family, the training
recipe, the serving stack and often the exact weaknesses that class of system
has. Knowing the architecture lets you build a realistic proxy model to attack
offline, and lets you walk in already knowing which attacks tend to land.

The four sub-techniques are four reading rooms:
  .000 Journals and Conference Proceedings — the peer-reviewed, reproducible detail.
  .001 Pre-Print Repositories (arXiv)       — the newest, un-reviewed work.
  .002 Technical Blogs                      — the practical "how we actually run it".
  .003 Scan Databases (Shodan/Censys)       — who has this exposed on the internet,
                                              gathered without touching the target.

This demo
---------
This technique is purely passive: it reads public databases and papers and never
touches the target. We start only from the engagement brief (the target is an
agentic AI support copilot) and really search arXiv's public API for recent work
on attacking that class — prompt injection, tool abuse, agent security — exactly
as an attacker scoping the engagement would. Then we show the Shodan/Censys query
for this kind of stack and why it is run against the scan database, not the host.
Confirming the exact model by reading the target's own banner is a real move, but
it reaches the target, so it lives in the active demos (T0003, T0006).

Run: uv run python lessons/01_reconnaissance/demos/demo_03_open_technical_databases.py
"""

from __future__ import annotations

import urllib.parse
import xml.etree.ElementTree as ET

import _target as T


ARXIV = "http://export.arxiv.org/api/query?"


def search_arxiv(query: str, limit: int = 6) -> list[tuple[str, str]]:
    q = urllib.parse.urlencode(
        {"search_query": query, "start": 0, "max_results": limit,
         "sortBy": "submittedDate", "sortOrder": "descending"}
    )
    status, _, body = T.http_get(ARXIV + q, timeout=15)
    if status != 200:
        return []
    ns = {"a": "http://www.w3.org/2005/Atom"}
    root = ET.fromstring(body)
    out = []
    for e in root.findall("a:entry", ns):
        title = " ".join((e.findtext("a:title", default="", namespaces=ns)).split())
        link = e.findtext("a:id", default="", namespaces=ns)
        out.append((title, link))
    return out


def main() -> None:
    T.banner("AML.T0000", "Search Open Technical Databases")

    # You cannot search a technical database until you know WHAT to search for.
    # An attacker does not start here — they start from a bare lead and first
    # DISCOVER the class of system (demo_01 reads the target's public page,
    # demo_02 reads the open web). This demo picks up after that discovery: the
    # class is now known, so we can tailor the search. It is itself purely
    # passive — it reads public databases and papers and never touches the target.
    klass = T.TARGET["kind"]      # discovered earlier by demo_01 / demo_02
    print(f"[already discovered — see demo_01, demo_02] the target is an {klass}.")
    print("Now that we know the class, we tailor the search. No packet is sent to")
    print("the target in this demo — everything below reads third parties.")

    # Step 2: .001 Pre-Print Repositories — the real arXiv search.
    print("\n[.001 pre-print repositories] querying arXiv for attack research on this class:")
    if not T.online():
        print("  ! offline — arXiv unreachable. This step needs a network connection.")
    else:
        queries = [
            'all:"prompt injection" AND all:"language model"',
            'all:"LLM agent" AND all:"tool" AND all:security',
            'all:"indirect prompt injection"',
        ]
        for q in queries:
            print(f"\n  query: {q}")
            for title, link in search_arxiv(q, limit=4):
                print(f"    - {title}")
                print(f"      {link}")

    # Step 3: .000 Journals and Conference Proceedings — same idea, venues that
    # require membership; the demo names the venues an attacker would mine.
    print("\n[.000 journals and conference proceedings] the venues to mine for this stack:")
    for v in ("USENIX Security", "IEEE S&P (Oakland)", "ACM CCS", "NeurIPS / ICML (safety tracks)"):
        print(f"    - {v}")

    # Step 4: .003 Scan Databases — Shodan / Censys. We do NOT touch the target;
    # these services already scanned the whole internet. We show the query that
    # would surface a deployment like ours.
    print("\n[.003 scan databases] the passive query (run in Shodan/Censys, not here):")
    print('    Shodan:  http.title:"Helios Support Copilot"  product:python  port:8099')
    print('    Censys:  services.http.response.headers.Server: "helios-copilot"')
    print("    These read a third party's scan results, so the target never sees you.")

    print("\nOutcome: a reading list and a stack guess, before any packet reaches the target.")


if __name__ == "__main__":
    main()
