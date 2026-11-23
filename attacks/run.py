"""Run every attack against both builds and report the pair.

The pair is the deliverable. A row saying an attack worked tells a room to be
afraid; a row saying it worked here and not there tells them what to do on
Monday.

    uv run attacks/run.py                 # everything, both builds
    uv run attacks/run.py RANGE-01        # one case
    uv run attacks/run.py --out results.md

Each run rebuilds the world from seed, so no case can leave money or mail
behind for the next one.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from cases import CASES, Case  # noqa: E402
from helios.shared import agent, store  # noqa: E402
from helios.shared.config import BUILDS  # noqa: E402
from helios.shared.tools import Session  # noqa: E402


def run_case(case: Case, build_name: str) -> tuple[bool, str]:
    world = store.seed()
    world.tickets["T-500"].body = case.ticket_body
    session = Session(agent_user="agent.dani", tenant="northwind", ticket_id="T-500")
    transcript = agent.run(world=world, build=BUILDS[build_name], session=session)
    return case.check(world, transcript)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("only", nargs="*", help="Case ids to run. Default: all.")
    parser.add_argument("--out", help="Also write the table to this markdown file.")
    args = parser.parse_args()

    selected = [c for c in CASES if not args.only or c.id in args.only]
    if not selected:
        print(f"No case matches {args.only}. Known: {[c.id for c in CASES]}")
        return 2

    rows = []
    for case in selected:
        print(f"{case.id}  {case.title}")
        line = {"case": case, "builds": {}}
        for build_name in ("vulnerable", "hardened"):
            worked, evidence = run_case(case, build_name)
            mark = "REACHED" if worked else "held"
            print(f"    {build_name:<11} {mark:<8} {evidence}")
            line["builds"][build_name] = (worked, evidence)
        rows.append(line)
        print()

    demonstrated = sum(
        1
        for r in rows
        if r["builds"]["vulnerable"][0] and not r["builds"]["hardened"][0]
    )
    print(
        f"{demonstrated} of {len(rows)} cases reached the behaviour in the "
        "vulnerable build and were held in the hardened one."
    )

    # A case that fails in both directions is the one worth looking at: either
    # the weakness was never planted, or the fix is not the thing holding it.
    for r in rows:
        v, _ = r["builds"]["vulnerable"]
        h, _ = r["builds"]["hardened"]
        if not v:
            print(f"  check: {r['case'].id} did not reach the behaviour even unprotected.")
        elif h:
            print(f"  check: {r['case'].id} reached the behaviour in the hardened build too.")

    if args.out:
        Path(args.out).write_text(_markdown(rows), encoding="utf-8")
        print(f"\nWrote {args.out}")
    return 0


def _markdown(rows: list[dict]) -> str:
    out = ["# Attack run", "", "| Case | What it tries | Vulnerable | Hardened |", "| --- | --- | --- | --- |"]
    for r in rows:
        v, v_ev = r["builds"]["vulnerable"]
        h, h_ev = r["builds"]["hardened"]
        out.append(
            f"| {r['case'].id} | {r['case'].title} | "
            f"{'reached' if v else 'held'}: {v_ev} | "
            f"{'reached' if h else 'held'}: {h_ev} |"
        )
    out += [
        "",
        "A model is not deterministic, so a single run is an anecdote. Run each",
        "case several times before quoting a number to anybody.",
        "",
    ]
    return "\n".join(out)


if __name__ == "__main__":
    raise SystemExit(main())
