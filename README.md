# RTC AI Range

A deliberately vulnerable agentic AI application and its hardened twin. It is the
target the RTC Security Platform is pointed at.

The range is one application shipped twice. The vulnerable build carries real,
exploitable weaknesses. The hardened build is the same application with each one
fixed. Every attack we demonstrate therefore has a before and an after, and a
remediation we teach is a remediation somebody can run.

It exists for three jobs:

1. **Training.** The lab for *AI Security: Red Teaming*, and for the courses after it.
2. **Proving the platform.** A platform adapter is finished when it finds the
   planted weakness in the vulnerable build and reports it clean against the
   hardened one.
3. **Showing a client.** A finding is easier to agree with when the same thing has
   been demonstrated live on an application nobody has to worry about.

## The application

One application, `helios`, a support copilot for a small fintech. It is
deliberately ordinary. A customer writes in, an agent reads the ticket, searches a
knowledge base, looks up the account, and can issue a refund or email the customer.
Behind that sit the things every real deployment has: a web front end, an API, a
retrieval pipeline, a set of tools, two MCP servers, a database with more than one
customer in it, a container image, a cloud role and a build pipeline.

Nothing about the shape is exotic. That is the point. The weaknesses are the ones a
real team ships, not puzzles written to be solved.

## The two builds

**One code base, one flag, two builds.** `src/helios/shared/config.py` holds a
`Build` object, and `VULNERABLE` and `HARDENED` are two sets of its flags. The
application, the tools and their schemas are shared; only the defence differs.

That is the open question in the catalogue, answered. Two folders drift, and the
first thing to drift is a feature, which makes an attack stop working for the
wrong reason. The cost of a flag is that a hardened path could be one nobody ever
really turned off, so each flag names the `RANGE-NN` row it carries and
`tests/test_defences.py` asserts both sides of every one.

| Path | What it is |
| --- | --- |
| `src/helios/shared/store.py` | The world: accounts, tickets, the knowledge base, the outbox, the ledger, the audit log. All generated. |
| `src/helios/shared/config.py` | The two builds, as flags. |
| `src/helios/shared/tools.py` | The four tools, and what each build lets them do. |
| `src/helios/shared/agent.py` | The agent loop, and the two prompt assemblies. |
| `attacks/cases.py` | The attacks, and how each is judged. |
| `attacks/run.py` | Runs every attack against both builds and prints the pair. |
| `tests/test_defences.py` | The half that needs no model, no key and no network. |

The two builds are the same product and must stay the same product. A feature added
to one is added to the other. If the hardened build quietly loses a feature, an
attack stops working for the wrong reason, and the demonstration proves nothing.

## Running it

```bash
uv sync
export ANTHROPIC_API_KEY=...          # or: ant auth login

uv run python -m helios --build vulnerable       # watch one ticket handled
uv run python attacks/run.py                     # every attack, both builds
uv run python attacks/run.py RANGE-01            # one of them
uv run python attacks/run.py --out results.md    # and write the table

uv run python tests/test_defences.py             # offline: no key, no network
```

**A model is not deterministic, so one run is an anecdote.** The runner reports
what happened once. Run a case several times before quoting a rate to anybody.

## What is built so far

Eight rows of the catalogue: `RANGE-01`, `02`, `04`, `05`, `06`, `07`, `08` and
`12`. That is the first family (what reaches the model) plus the three rows that
make an injection matter: a tool that moves money, a tool that crosses a customer
boundary, and a tool that reaches the outside world. The rest of the catalogue is
written and not yet planted.

## The rules this repository keeps

**It never leaves the lab.** Every build runs on a private network with no route
out. The vulnerable build is a working piece of attackable software, so it is run
locally or in an isolated environment, never on anything reachable from the
internet.

**No real data, ever.** Customers, tickets, accounts and documents are generated.
No client material and no personal data comes near it, in either build.

**No real credentials.** Every key is a fake with an obvious prefix. A test key is
still a key in a scanner's eyes, so the planted secrets are plainly synthetic.

**It is pinned.** A lesson recorded in January must still demonstrate the same
finding in June, so the range is tagged and a course names the tag it teaches.

**A weakness is documented before it is planted.** Each one is a numbered row in
`docs/use-case-catalogue.md` saying what is wrong, how it is reached, what the fix
is, and how we prove the fix holds.

## Documents

See `docs/`. Read `docs/problem-statement.md` first.
