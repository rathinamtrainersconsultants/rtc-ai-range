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

## Why reconnaissance comes first, and why it is its own tactic

Every attack later in the course is only as good as what you knew before you
started it. Recon is where you learn the model family (so you can build a proxy
and practise offline), the serving stack (so you know which bugs it tends to
have), the endpoints (so you know where to knock), the retrieval sources (so you
know what you can poison), and the identities (so you know who to impersonate).
Done well it is almost invisible, because most of it reads other people's indexes
rather than touching the target. That invisibility is the discipline the lesson
teaches: the attacker who rushes to the payload attacks the wrong thing.

Recon splits into **passive** (no packet reaches the victim — open databases,
vulnerability write-ups, scan databases, public code, the open web) and **active**
(you touch the system — scanning, probing the trigger channel). Passive first, always, because active scanning is logged and the target can see
you coming. Demos 00, 01, 04, 95 are passive and never touch the target; demos 03,
06, 64, 87 reach it (reading its own pages, scanning it, probing its trigger
channel); 116 is autonomous and does both under the model's control.

## Set up once

```bash
uv sync                                   # installs the anthropic SDK (for RECON_BACKEND=claude)
uv run python -m helios.surface           # start the live target; leave it running
# in a second terminal, run any demo:
uv run python lessons/01_reconnaissance/demos/demo_06_active_scanning.py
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
→ `demo_00_open_technical_databases.py` is purely passive: it starts from the
engagement brief (never the target), really searches arXiv for attacks on this
class, and shows the Shodan/Censys query that finds a deployment like this one.
No packet reaches the target — confirming the exact model by reading its banner is
active recon and lives in demos 03 and 06.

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
