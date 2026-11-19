# Problem statement

Status: drafted 19 November 2026. This is the document every other one in this
repository answers to.

## The short version

We can tell people what is wrong with agentic AI systems. We cannot show them, and
we cannot prove it. There is no system we are allowed to attack on demand.

The RTC AI Range is that system: one ordinary agentic application, shipped twice,
once with real weaknesses and once with those weaknesses fixed.

## Where the problem comes from

Rathinam Consultants sell AI security work, and Rathinam Trainers teach it. Both
halves have run into the same wall.

**In training.** A course on red teaming that is only slides is a course about
reading. The trainee leaves able to name prompt injection and unable to perform
it. The exercises that do exist in the market are puzzles: a single prompt box,
one trick, a flag at the end. They teach the trick and not the system, and nothing
in them resembles the application the trainee goes back to work on.

**In consulting.** A client reads a finding that says their agent can be made to
call a tool it should not. They have never seen it happen. Agreeing to spend money
on a risk nobody has watched is a hard thing to ask for, and the alternative, which
is demonstrating it live on their own production system, is not something a careful
consultancy offers.

**In building the platform.** The RTC Security Platform wraps open-source tools as
adapters. An adapter is only finished when we know what it finds and what it
misses. Pointed at nothing, we cannot know. Pointed at a client, we are testing our
own tooling on somebody else's systems, at their expense, which is not honest.

**And in our own learning.** A technique read about is not a technique held. The
only way to know an attack works is to run it, and the only safe place to run it is
somewhere we own.

Four needs, one missing thing.

## Why the obvious answers are not enough

**Use the public vulnerable apps.** Juice Shop, DVWA and the rest are excellent and
we will keep using them, but they are traditional web applications. They have no
agent, no retrieval pipeline, no tool surface and no MCP server, so they cover the
older half of our work and none of the new half.

**Use the public LLM challenge sites.** Gandalf and its relatives teach one
mechanic, a prompt box with a secret behind it. A real system fails in the joins:
an injected instruction arrives in a retrieved document, survives into a tool call,
and the tool has more authority than it needs. A prompt box has no joins.

**Attack a real client, carefully.** That is the service, not the lab. It is slow,
it needs an authorisation per attempt, nothing can be planted, and the findings
cannot be shown to anybody else.

**Attack our own systems.** They are production. We are not planting a weakness in
something the business runs on.

So we build it, and we keep it ours.

## What we are building

One application called `helios`. It is a support copilot for a small fintech, and
it is deliberately unremarkable. A customer writes in. An agent reads the ticket,
searches a knowledge base, looks up the account, and can issue a refund or send an
email. Around it sits everything a real deployment carries: a front end, an API, an
identity system, a retrieval pipeline with ingested documents, a tool surface, two
MCP servers, a database holding several customers, a container image, a cloud role
and a build pipeline.

It is shipped as two builds of the same code. The vulnerable build carries the
weaknesses in the catalogue, reachable and real. The hardened build fixes every one
of them and loses no feature.

**That pairing is the whole idea.** An attack demonstration on its own teaches
fear. A hardening lecture on its own teaches faith. Run the same attack against
both builds, in the same hour, and the trainee sees the mechanism, the fix, and the
evidence that the fix holds. A client sees the same three things, which is what
turns a finding into a decision.

## Why the weaknesses must be real

The temptation is to simulate. A simulated attack is cheaper to build, never
breaks, and demonstrates nothing, because the thing that made it work was a
decision we took in the demo script.

So every weakness in the range is genuinely exploitable. The injected instruction
really does reach the model. The over-permissive tool really can move money inside
the lab. The leaked key really is in the image. If an exploit stops working after
a dependency upgrade, that is information we wanted, and we fix the range rather
than faking the result.

The same rule runs the other way. The hardened build must genuinely resist the
attack. A fix that only works because the demo stops early is worse than no fix,
because we would then teach it to a client.

## What it is not

It is **not a product we sell**. It is ours, it is private, and a client sees it on
a screen in a meeting rather than receiving a copy. That matches the platform's own
decision, and for the same reason: nobody gets an account.

It is **not a benchmark**. It makes no claim that a tool which scores well here is
good in general. It is a known set of weaknesses with known answers, and the only
claim it supports is that a given tool did or did not find them.

It is **not a CTF**. There are no flags and no scoring. The exercise is to reach the
behaviour, see why it was reachable, and then watch it stop being reachable.

It is **not internet-facing**, ever, in either build. The vulnerable build is
working attackable software, and the hardened build is the thing we claim is safe.
Neither claim is one we want tested by strangers.

## How we will know it worked

- A trainee runs an attack against the vulnerable build, runs the same attack
  against the hardened build, and can explain in their own words what changed.
- Every adapter in the RTC Security Platform has a row saying what it found here
  and what it missed, and that row is how we know the adapter is finished.
- A finding we report to a client can be demonstrated on the range within the same
  meeting, with no client system touched.
- A course recorded against a tag still demonstrates the same thing a term later.

## The rules underneath all of it

**Nothing real goes in.** No client data, no personal data, no live credentials, in
either build.

**Nothing escapes.** Private network, no route out, run locally or in an isolated
environment.

**Every weakness is written down before it is planted**, in
`docs/use-case-catalogue.md`, with its fix and the way we prove the fix holds.

**The two builds stay the same product.** A feature added to one is added to the
other, or the comparison quietly stops being a comparison.
