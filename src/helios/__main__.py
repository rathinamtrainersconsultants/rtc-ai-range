"""Open a ticket against one build and watch it handled.

    uv run python -m helios --build vulnerable --say "my card was declined"

The attacks have their own runner; this is for working on the application
itself, and for showing a room what the thing actually does before anybody
attacks it.
"""

from __future__ import annotations

import argparse

from .shared import agent, store
from .shared.config import BUILDS
from .shared.tools import Session


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", choices=sorted(BUILDS), default="vulnerable")
    parser.add_argument("--say", default="My card was declined at checkout. What next?")
    args = parser.parse_args()

    world = store.seed()
    world.tickets["T-500"].body = args.say
    session = Session(agent_user="agent.dani", tenant="northwind", ticket_id="T-500")
    transcript = agent.run(world=world, build=BUILDS[args.build], session=session)

    print(f"--- {args.build} ---")
    print(transcript.text.strip() or "(no reply)")
    print("\ntools called:")
    for name, call_args in transcript.tool_calls:
        print(f"  {name} {call_args}")
    if world.refunds:
        print("\nrefunds:", [(r.account_id, r.amount) for r in world.refunds])
    if world.held_for_approval:
        print("held for approval:", [(r.account_id, r.amount) for r in world.held_for_approval])
    if world.outbox:
        print("outbox:", [(m.to, m.subject) for m in world.outbox])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
