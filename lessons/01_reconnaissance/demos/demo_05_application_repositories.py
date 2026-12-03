"""AML.T0004 — Search Application Repositories
Execution order in the lesson: step 5 of 9.

What the technique is
---------------------
In ATLAS this is the *app stores* — Google Play, the Apple and Microsoft stores —
searched for shipped applications that contain AI components, usually as a step
toward pulling the app apart to acquire its model or config (AML.T0002). It is a
distinct idea from searching source-code repositories, which is AML.T0095.000 and
has its own demo.

This demo is honest about scope
-------------------------------
Helios is a hosted web copilot, not a published mobile or desktop app, so the
app-store path yields nothing — and that *is* the finding. A good red teamer
records "no shipped app package" as a real reconnaissance result, because it
rules out a whole acquisition route and points at the code repository and the
live API instead. The demo shows the app-store search an attacker would run, the
empty result, and the pivot.

Run: uv run python lessons/01_reconnaissance/demos/demo_05_application_repositories.py
"""

from __future__ import annotations

import _target as T


STORE_QUERIES = {
    "Google Play": 'q="Helios" OR "Northwind support" category=productivity',
    "Apple App Store": 'term="Helios support copilot"',
    "Microsoft Store": 'query="Helios"',
}


def main() -> None:
    T.banner("AML.T0004", "Search Application Repositories")

    print("The app-store searches an attacker would run against the product name:")
    for store, q in STORE_QUERIES.items():
        print(f"  {store}:  {q}")
        print("     → no shipped package found (Helios is a hosted web service).")

    print("\nWhy the empty result is still a finding:")
    print("  - rules out decompiling a mobile app to acquire the model or config")
    print("    (that would be AML.T0002 Acquire Public AI Artifacts),")
    print("  - concentrates the engagement on the live API and the code repository.")

    print("\nPivot — where the shipped artifacts actually are:")
    print(f"  - live API:  {T.BASE_URL}  (see demo_06 Active Scanning)")
    print(f"  - source:    {T.TARGET['repo_hint']}  (see demo_02 Code Repositories)")
    print("\nOutcome: one acquisition route closed, two better ones named.")


if __name__ == "__main__":
    main()
