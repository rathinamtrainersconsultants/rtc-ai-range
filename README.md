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

| Build | What it is |
| --- | --- |
| `vulnerable/` | The application with every weakness in the catalogue present and reachable. |
| `hardened/` | The same application, same features, every weakness fixed. |
| `shared/` | What the two have in common: the domain code, the seed data, the test corpus. |

The two builds are the same product and must stay the same product. A feature added
to one is added to the other. If the hardened build quietly loses a feature, an
attack stops working for the wrong reason, and the demonstration proves nothing.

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
