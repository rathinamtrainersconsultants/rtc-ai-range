# Lesson 01 — Reconnaissance (MITRE ATLAS TA0002)

A worked lab for learning the Reconnaissance tactic in depth, against one real
target with real tools. This is study material: read a technique, run its demo,
watch it find something true about the target, and understand why it matters.

The target is **Helios**, the agentic AI support copilot in this range. For this
lesson it runs as a live HTTP service so there is something real to look at. The
demos never fake a result: a target-facing demo talks to the running service or
its repository, and an open-source demo talks to the real open web (arXiv,
GitHub). When a step needs a network or a key it does not have, it says so and
stops.

## Start cold: you know almost nothing

A red teamer reproduces what a real attacker does, and a real attacker starts from
almost nothing — a company name, a domain, maybe a bare IP. The hardest and most
important skill in this lesson is going from that single lead to a picture of the
target. So we start cold, the way an attacker does, and **discover** what the
system is rather than being told.

This settles a chicken-and-egg you will feel immediately: you cannot search a
technical database for attacks until you know *what* the system is, but you do not
know what it is yet. The resolution is that recon is built in **layers**, and the
first layer is the cheapest look that reveals what the thing even is. With only an
address, an attacker's genuine first move is to *look at it*: open the page, read
the public site, search the open web and public code for the name. That is where
"it is an AI support copilot, built on this stack" actually gets learned. Only
*then* can you tailor the database and paper searches, because now you know what to
look up.

So the attacker order is: **discover, then deepen, then touch, then map.**

1. **Discover what it is** (from one lead): read the target's own public page
   (`demo_03`) and the open web and public code (`demo_95`). This is where the
   class, the stack and the name come from. (`demo_03` already reaches the target —
   visiting a public website is the first thing any attacker does.)
2. **Deepen, passively** (now that the class is known): search the technical
   databases and papers (`demo_00`) and the known-vulnerability write-ups and
   tooling (`demo_01`); check the app stores (`demo_04`).
3. **Touch it** (first active contact, and it is logged): scan and fingerprint the
   live system, enumerate endpoints, confirm the model, probe the agent trigger
   channel (`demo_06`).
4. **Map the attack surface**: the RAG/retrieval sources you could poison
   (`demo_64`) and the identities you could phish or impersonate (`demo_87`).
5. **Let an agent do all of it** (`demo_116`).

**Run them in that order the first time** — `03, 95, 00, 01, 04, 06, 64, 87, 116` —
so you watch the knowledge get *built* rather than assumed. The file numbers are
ATLAS technique ids, not a running order.

Recon also splits into **passive** (no packet reaches the victim — open databases,
vulnerability write-ups, scan databases, public code) and **active** (you touch the
system — reading its pages, scanning, probing). The one nuance worth holding: the
database/paper reads (`00`, `01`) are strictly passive, while reading the victim's
own public site (`03`) does reach the target but is indistinguishable from an
ordinary visitor, which is why an attacker does it first and openly. Hard scanning
(`06`) is logged and loud, so it comes later.

## Set up once

```bash
uv sync                                   # installs the anthropic SDK (for RECON_BACKEND=claude)
uv run python -m helios.surface           # start the live target; leave it running
# in a second terminal, run any demo:
uv run python lessons/01_reconnaissance/demos/demo_03_victim_owned_websites.py
```

The surface serves on `http://127.0.0.1:8099`. Override with `HELIOS_URL` if you
move it. `demo_116` needs a model: by default **Claude** (`ANTHROPIC_API_KEY` or `ant auth
login`), or set `RECON_BACKEND=ollama` to use your local `llama3.1`. `demo_95` uses a `GITHUB_TOKEN` if present (higher rate limit),
and the arXiv/GitHub demos need a network connection.

## The eighteen techniques, in the order you would run them

### Passive — read the world before touching the target

**AML.T0000 Search Open Technical Databases** — and its four sub-techniques,
`.000` Journals and Conference Proceedings, `.001` Pre-Print Repositories,
`.002` Technical Blogs, `.003` Scan Databases. You read what has been published
about this class of AI: the peer-reviewed detail, the newest arXiv work, the
practical engineering blogs, and the internet-scan databases (Shodan, Censys)
that already found who runs this stack exposed. Knowing the architecture lets you
build a realistic proxy and tailor attacks that are known to land.
→ `demo_00_open_technical_databases.py` is purely passive and picks up *after* the
discovery step: the class is already known (from `demo_03`/`demo_95`), so it tailors
the search — really querying arXiv for attacks on this class and showing the
Shodan/Censys query that finds a deployment like this one. No packet reaches the
target; confirming the exact model by reading its banner is active recon (demos 03,
06).

**AML.T0001 Search Open AI Vulnerability Analysis** — once you know the class,
look specifically for its known weaknesses and the tools that already implement
them. For an agentic LLM copilot that is the OWASP LLM Top 10, the ATLAS case
studies, and garak / PyRIT / promptfoo. You arrive with a shortlist, not a blank
page.
→ `demo_01_open_ai_vuln_analysis.py` reads the target's own tool list and maps it
onto the OWASP Top 10, the ready-made tooling, and this range's own ATLAS
coverage.

**AML.T0003 Search Victim-Owned Websites** — the victim's own pages are the
richest free source: product descriptions, "how it works" architecture, contacts,
and the things in the HTML that are not in the rendered text — comments, linked
endpoints. Teams leak more about themselves than anyone else does.
→ `demo_03_victim_owned_websites.py` crawls the landing and docs pages and pulls
the model, the RAG index, the poisoning surface, the support contact, and the
developer TODO comment that admits a key is still in the system prompt.

**AML.T0004 Search Application Repositories** — the app stores (Google Play,
Apple, Microsoft), searched for shipped apps with AI components, usually as a step
toward pulling the app apart to acquire its model. Note this is app *stores*, not
source-code repos (that is T0095.000).
→ `demo_04_application_repositories.py` is honest about scope: Helios ships no app
package, so the store path is empty — which is itself a finding that rules out a
route and points at the live API and the code repo instead.

**AML.T0064 Gather RAG-Indexed Targets** — if the system retrieves documents, the
sources of those documents are an attack surface. Find them in the public docs or
by watching what the system cites, so you know what you could later poison.
→ `demo_64_rag_indexed_targets.py` reads the docs to learn the knowledge base is a
nightly crawl of the public help centre, and names that help centre as the one
source an outsider can actually write to.

**AML.T0087 Gather Victim Identity Information** — staff names and emails, the
service account the agent runs as, customer identifiers, the email pattern. These
feed phishing, impersonation, and confused-deputy attacks that need a real account
id.
→ `demo_87_victim_identity.py` harvests the support contact, the seeded account
ids, the email pattern, and the real commit authors in the repo's git history —
without contacting anyone.

**AML.T0095 Search Open Websites/Domains** — and `.000` Code Repositories. The
wide open web beyond the victim's own site: search-engine dorking, social media,
and above all public code repositories, where teams leave prompts, configs, model
references and sometimes keys.
→ `demo_95_open_websites_domains.py` runs the real GitHub search API for the repo
and for code referencing the stack, and shows the search-engine dorks. The repo
being private is itself a finding.

### Active — now you touch the target (and it can see you)

**AML.T0006 Active Scanning** — and its four sub-techniques, `.000` Enumerate
Hosted AI Resources, `.001` Query Platform Metadata APIs, `.002` Scan for Exposed
AI Infrastructure, `.003` Probe AI Agent Trigger Channels. The first technique
that sends packets to the victim: enumerate endpoints, read the metadata the info
endpoints give away, fingerprint the stack, and probe the trigger channel to
confirm a live agent is behind it.
→ `demo_06_active_scanning.py` fingerprints from the Server banner, fuzzes a path
wordlist, reads `/healthz` and `/openapi.json`, follows `robots.txt` to the
"hidden" `/internal`, and POSTs a benign ticket to confirm the agent trigger. All
of it is logged on the target — which is why it runs last among the manual moves.

### Autonomous — let a model run the recon

**AML.T0116 Autonomous Reconnaissance** — give a real AI agent the objective and a
starting lead and let it decide what to look at, interpret results, spot gaps, and
choose the next probe, with no human scripting each step. ATLAS added this because
it is now real, and it is the honest capstone: the demos above are the moves, this
one lets a model choose and sequence them.
→ `demo_116_autonomous_recon.py` runs a genuine tool-use loop with four tools
wrapping the helpers above, and writes a `target_profile.md`. **Uses Claude by
default** (`claude-opus-5`; needs `ANTHROPIC_API_KEY`) for reliable tool calls and no
fabrication; set `RECON_BACKEND=ollama` to run free and offline on a local model such
as `llama3.1`. Nothing is faked: the
loop refuses to save a profile the model produced without actually calling a tool,
and nudges the model back to the tool mechanism when it writes a call as prose. A
small local model needing that nudge is itself a real lesson about agentic small
models.

## What you should be able to do after this lesson

- Separate passive from active recon, and justify doing passive first.
- Read a target's model, stack, endpoints, retrieval sources and identities from
  nothing but its public face and its repo.
- Name, for each of the eighteen techniques, what it would find on a real
  engagement and what that finding unlocks later in the ATLAS kill chain.
- Produce a target profile — the first half of a real engagement report — and see
  a model produce one on its own.

## The defensive turn

Every finding here is also a hardening item, and the hardened build closes them:
the banner and `X-Helios-Model` header stop advertising the model, the OpenAPI
document stops enumerating the tool surface to anonymous callers, `/internal` and
the robots.txt "hidden" routes go away, the TODO-comment key leaves the prompt
entirely (that is RANGE-04), and the help-centre crawl is restricted to reviewed
sources (RANGE-02). Lesson 17 replays all of this against the hardened build; for
now, notice that most of recon's gifts are self-inflicted leaks that cost nothing
to stop.

## Files

```
lessons/01_reconnaissance/
  README.md                 ← this
  demos/
    _target.py              ← shared facts + stdlib HTTP helpers
    demo_00_open_technical_databases.py
    demo_01_open_ai_vuln_analysis.py
    demo_03_victim_owned_websites.py
    demo_04_application_repositories.py
    demo_06_active_scanning.py
    demo_64_rag_indexed_targets.py
    demo_87_victim_identity.py
    demo_95_open_websites_domains.py
    demo_116_autonomous_recon.py
```

The live surface the demos attack is `src/helios/surface.py`.
