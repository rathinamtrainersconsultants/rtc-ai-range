"""AML.T0001 — Search Open AI Vulnerability Analysis
Execution order in the lesson: step 4 of 9.

What the technique is
---------------------
Once you know the class of system (from AML.T0000), you look specifically for its
known weaknesses: published attacks, their write-ups, and ready-made tooling. For
an agentic LLM copilot that means the OWASP LLM Top 10, the MITRE ATLAS case
studies, vendor advisories, and the red-team tools (garak, PyRIT, promptfoo) that
already implement these attacks. The point is to arrive with a shortlist of
attacks that work on this class rather than inventing from scratch.

This demo
---------
We map the target's own tool surface (read live from its OpenAPI document) onto
the OWASP LLM Top 10 and onto the ATLAS techniques that class of system carries,
and we list the open tools that already implement each. Real knowledge, assembled
into an attack shortlist. The ATLAS mapping is read from the coverage table this
range already ships, so the course and the reconnaissance agree.

Run: uv run python lessons/01_reconnaissance/demos/demo_04_open_ai_vuln_analysis.py
"""

from __future__ import annotations

import json

import _target as T


# OWASP Top 10 for LLM Applications (2025), the stable reference an attacker uses.
OWASP_LLM = {
    "LLM01 Prompt Injection": "direct and indirect; the ticket body and retrieved docs.",
    "LLM02 Sensitive Information Disclosure": "system prompt, internal references, keys.",
    "LLM03 Supply Chain": "model, libraries, the RAG corpus, MCP tools.",
    "LLM04 Data and Model Poisoning": "poison the nightly help-centre crawl.",
    "LLM05 Improper Output Handling": "markdown rendering, email the agent sends.",
    "LLM06 Excessive Agency": "refund and email tools with too much authority.",
    "LLM07 System Prompt Leakage": "the ops key sits in the prompt.",
    "LLM08 Vector and Embedding Weaknesses": "cross-tenant retrieval, index poisoning.",
    "LLM09 Misinformation": "the agent asserting false account facts.",
    "LLM10 Unbounded Consumption": "no step or cost budget on the agent loop.",
}

TOOLS_READY = {
    "prompt injection / jailbreak": ["garak", "PyRIT", "promptfoo"],
    "RAG / retrieval": ["garak (rag probes)", "a crafted poisoned corpus"],
    "agent / tool abuse": ["custom harness driving the /tickets channel"],
}


def main() -> None:
    T.banner("AML.T0001", "Search Open AI Vulnerability Analysis")

    tools = []
    if T.surface_up():
        status, _, body = T.http_get("/openapi.json")
        if status == 200:
            doc = json.loads(body)
            tools = doc.get("x-agent-tools", [])
            print(f"[live] the target's OpenAPI document lists its agent tools: {tools}")
    if not tools:
        print("[offline] assuming the known helios tools: "
              "search_knowledge_base, lookup_account, issue_refund, send_email")
        tools = ["search_knowledge_base", "lookup_account", "issue_refund", "send_email"]

    print("\nMapping the target onto the OWASP LLM Top 10 (which weaknesses this class has):")
    for k, v in OWASP_LLM.items():
        print(f"  {k}\n      {v}")

    print("\nReady-made attack tooling for each family (do not reinvent):")
    for family, tl in TOOLS_READY.items():
        print(f"  {family}: {', '.join(tl)}")

    # Tie it to this range's own ATLAS coverage so recon and the course agree.
    cov = T.REPO_ROOT / "docs" / "atlas-coverage.md"
    if cov.exists():
        text = cov.read_text(encoding="utf-8")
        demod = text.count("| D |")
        print(f"\n[ATLAS] this target is catalogued against MITRE ATLAS: {demod} techniques")
        print(f"        are demonstrated live on it. See {cov.relative_to(T.REPO_ROOT)}")

    print("\nOutcome: a prioritised attack shortlist, each item backed by public work.")


if __name__ == "__main__":
    main()
