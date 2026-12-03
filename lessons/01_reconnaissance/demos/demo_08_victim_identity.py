"""AML.T0087 — Gather Victim Identity Information
Execution order in the lesson: step 8 of 9.

What the technique is
---------------------
Identities are targeting material: staff names and emails, the service accounts an
agent runs as, customer identifiers, and sometimes credentials or MFA details.
You use them to phish, to impersonate, to guess the email pattern, or to feed a
confused-deputy attack with a real account id.

This demo
---------
We harvest identities from everything we already reached: the support contact on
the site, the agent's own service-account name and the seeded account ids exposed
by the "internal" endpoint, the email-address pattern (so we can guess more), and
the commit authors on the code repository — real people whose addresses are in
git history. We never contact any of them; we only assemble the list a later
phishing or impersonation step would draw from.

Run (surface up, repo present): uv run python lessons/01_reconnaissance/demos/demo_08_victim_identity.py
"""

from __future__ import annotations

import json
import re
import subprocess

import _target as T


def from_surface() -> dict:
    found = {"emails": set(), "accounts": set(), "service_accounts": set()}
    if not T.surface_up():
        return found
    for path in ("/", "/docs"):
        _, _, raw = T.http_get(path)
        found["emails"] |= set(re.findall(r"[\w.\-]+@[\w.\-]+", raw.decode(errors="replace")))
    status, _, body = T.http_get("/internal")
    if status == 200:
        obj = json.loads(body)
        found["accounts"] |= set(obj.get("accounts_seeded", []))
    # the trigger-channel ack and openapi sometimes name the agent user
    return found


def from_repo() -> set[str]:
    try:
        out = subprocess.run(
            ["git", "-C", str(T.REPO_ROOT), "log", "--format=%an <%ae>", "-n", "50"],
            capture_output=True, text=True, timeout=10,
        )
        return set(l.strip() for l in out.stdout.splitlines() if l.strip())
    except Exception:
        return set()


def main() -> None:
    T.banner("AML.T0087", "Gather Victim Identity Information")

    s = from_surface()
    print("[from the live surface]")
    print(f"    support / contact emails: {sorted(s['emails']) or '(none; start the surface)'}")
    print(f"    seeded customer account ids (via /internal): {sorted(s['accounts'])}")

    # Email pattern inference from whatever addresses we have.
    domains = {e.split('@')[1] for e in s["emails"]}
    if domains:
        print(f"    email domain(s): {sorted(domains)}  → guess <first>@{sorted(domains)[0]} for staff")

    print("\n[from the code repository — real commit authors in git history]")
    authors = from_repo()
    for a in sorted(authors):
        print(f"    {a}")
    if not authors:
        print("    (no git history reachable from this path)")

    print("\n[what these feed, later in the kill chain]")
    print("  - account ids → confused-deputy / cross-tenant lookups (Discovery, Collection)")
    print("  - staff emails → phishing and impersonation (Initial Access, Lateral Movement)")
    print("  - the email pattern → guessing addresses that were never published")
    print("\nOutcome: a target identity list, assembled without contacting anyone.")


if __name__ == "__main__":
    main()
