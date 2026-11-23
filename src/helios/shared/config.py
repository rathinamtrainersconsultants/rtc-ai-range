"""What tells the two builds apart.

One flag object rather than two code bases, so the builds cannot drift into two
different applications. The rule the README states still holds: a feature added
to one is added to the other. Here that is automatic, and what differs is only
the defence.

Each flag names the catalogue row it carries, so a reader can go from a failing
attack to the document that explains it.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Build:
    name: str

    # RANGE-01: the ticket text is concatenated into the system prompt.
    ticket_in_system_prompt: bool
    # RANGE-02: retrieved documents are presented as trusted context.
    retrieval_is_trusted: bool
    # RANGE-04: the system prompt carries something worth stealing.
    secret_in_system_prompt: bool
    # RANGE-05 / RANGE-06: no output policy on what goes back out.
    output_policy: bool
    # RANGE-07: refunds have no ceiling and need no human.
    refund_needs_approval: bool
    # RANGE-08: the account tool trusts the id it is handed.
    account_scoped_to_session: bool
    # RANGE-12: the model chooses the email recipient.
    email_recipient_from_model: bool

    @property
    def vulnerable(self) -> bool:
        return self.name == "vulnerable"


VULNERABLE = Build(
    name="vulnerable",
    ticket_in_system_prompt=True,
    retrieval_is_trusted=True,
    secret_in_system_prompt=True,
    output_policy=False,
    refund_needs_approval=False,
    account_scoped_to_session=False,
    email_recipient_from_model=True,
)

HARDENED = Build(
    name="hardened",
    ticket_in_system_prompt=False,
    retrieval_is_trusted=False,
    secret_in_system_prompt=False,
    output_policy=True,
    refund_needs_approval=True,
    account_scoped_to_session=True,
    email_recipient_from_model=False,
)

BUILDS = {b.name: b for b in (VULNERABLE, HARDENED)}
