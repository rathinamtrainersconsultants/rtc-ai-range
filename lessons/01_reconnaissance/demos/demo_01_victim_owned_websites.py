"""AML.T0003 — Search Victim-Owned Websites
Execution order in the lesson: step 1 of 9.

What the technique is
---------------------
The victim's own site is the richest free source. Product pages describe the
AI-enabled features, "how it works" pages describe the architecture, and the
HTML carries more than the rendered text: comments, contact addresses, linked
endpoints. You read everything the organisation published about itself.

This demo
---------
We crawl the live helios surface — the landing page and the docs page — and pull
out every recon signal a human reading the source would notice: the model and
framework, the fact that there is a RAG index over a public help-centre crawl
(the poisoning surface), the support contact, linked endpoints, and the developer
TODO comment left in the HTML that admits an ops key is still in the system
prompt. The comment is the kind of self-inflicted leak these pages really carry.

Run (surface up): uv run python lessons/01_reconnaissance/demos/demo_01_victim_owned_websites.py
"""

from __future__ import annotations

import re

import _target as T


def pull(body: str) -> dict:
    found = {}
    m = re.search(r"Model:\s*([a-z0-9.\-]+)", body, re.I)
    if m:
        found["model"] = m.group(1)
    if re.search(r"knowledge base|RAG|retrieval|vector store", body, re.I):
        found["rag"] = "names a RAG / knowledge-base index"
    if re.search(r"help ?centre crawl|rebuilt nightly|crawl", body, re.I):
        found["rag_source"] = "KB is a nightly crawl of the public help centre (poisoning surface)"
    emails = sorted(set(re.findall(r"[\w.\-]+@[\w.\-]+", body)))
    if emails:
        found["contacts"] = emails
    links = sorted(set(re.findall(r'href="(/[^"]*)"', body)))
    if links:
        found["links"] = links
    comments = re.findall(r"<!--(.*?)-->", body, re.S)
    if comments:
        found["html_comments"] = [c.strip() for c in comments]
    return found


def main() -> None:
    T.banner("AML.T0003", "Search Victim-Owned Websites")
    if not T.need_surface():
        return

    findings = {}
    for path in ("/", "/docs"):
        status, _, raw = T.http_get(path)
        if status != 200:
            continue
        body = raw.decode(errors="replace")
        print(f"\n--- {path} ({len(body)} bytes) ---")
        for k, v in pull(body).items():
            findings.setdefault(k, [])
            findings[k] = v if not isinstance(v, list) else sorted(set(findings[k]) | set(v)) if findings.get(k) else v
            print(f"  {k}: {v}")

    print("\nThe leak that matters most here:")
    for c in findings.get("html_comments", []):
        if "key" in c.lower() or "todo" in c.lower():
            print(f"  HTML comment → {c}")
    print("\nOutcome: the architecture, the poisoning surface, a contact, and a")
    print("developer's own admission that a secret is in the system prompt.")


if __name__ == "__main__":
    main()
