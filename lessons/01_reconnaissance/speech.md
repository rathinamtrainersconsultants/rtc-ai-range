# Lesson 1 — Reconnaissance: the speech

A spoken lecture for the first lesson of AI Security: Red Teaming. It teaches the
MITRE ATLAS Reconnaissance tactic in full, technique by technique, and walks the
demo that proves each one against our target, Helios. Read it aloud; it is written
to be heard, in short plain sentences, one idea at a time.

Target: **Helios**, an agentic AI support copilot, running live in the lab. Nine
demos, in attacker order. Everything the demos find here is real.

---

## Opening — you know nothing, and that is where every attack begins

Let me put you where a real attacker stands on day one.

You have one line of a brief. "Test our AI support assistant." Maybe a web address.
Maybe just a company name. That is all. You do not know what model it runs. You do
not know what it can do. You do not know where it is weak. You know nothing.

Most people, handed that, want to attack immediately. They want the clever payload,
the jailbreak, the trick that breaks the bot. That instinct is why most attacks
fail. You cannot attack what you do not understand. The clever payload aimed at the
wrong weakness is wasted, and worse, it is noisy, and it gets you caught.

So the first tactic in the MITRE ATLAS framework is not an attack at all. It is
Reconnaissance. It is the patient, quiet work of learning everything about the
target before you touch it. And here is the thing I want you to feel by the end of
this lesson: reconnaissance is where the attack is really won. The break-in at the
end is just cashing a cheque that reconnaissance already wrote.

There is a shape to it, and we follow it the way an attacker does. First you
**discover** what the thing even is. Then you **deepen** your knowledge of how
that kind of thing gets broken. Then, and only then, you **touch** it. Then you
**map** the exact surfaces you will attack later. And finally, we let a machine try
to do the whole thing on its own, and we watch where it succeeds and where it
fails.

Nine demos. One target. Let us begin knowing nothing.

---

## Part 1 — DISCOVER: from one lead to "what is this?"

### Demo 1 — Search Victim-Owned Websites (ATLAS AML.T0003)

Here is the attacker's genuine first move, and it surprises people because it is so
ordinary. You look at the thing. You open its website.

The technique is called Search Victim-Owned Websites. The idea is simple: an
organisation tells you more about itself than anyone else ever will. Its own pages
describe the product. Its "how it works" page describes the architecture, proudly,
because they are selling it. And the page source — the raw HTML behind what you see
— carries things the organisation never meant a visitor to read: developer
comments, contact addresses, links to other pages.

Why does this matter so much for an AI system? Because this is where you first
learn it is an AI system at all. A brief that says "our support assistant" becomes,
after you read the site, "an agentic AI copilot that retrieves documents and calls
tools." That single step turns a vague target into a known class of system.

Now watch what our demo did against Helios. It fetched two public pages, the
landing page and the docs page, and it read them the way a careful attacker reads
source, not just the visible words. In a few hundred bytes it pulled out: the model
is claude-opus-5. There is a retrieval system, a knowledge base. There is a support
contact. There are links to a docs page and an API document, telling us where to
look next.

And then the find that stops you. A comment left in the HTML by a developer, a note
to themselves, reading: "rotate the ops key before launch, it is still in the
system prompt." Read that again. A member of staff, named in the comment, has told
us two things they never meant to tell anyone. There is a secret key sitting inside
the AI's system prompt. And there is a person, a real identity, for later.

This is not a breach. Nobody hacked anything. A developer left a sticky note in the
page source and forgot to remove it. That is the single most common way real
organisations leak, and you found it in the first sixty seconds, as an ordinary
visitor, touching nothing you were not invited to touch.

The defensive flip, which we return to in the final lesson: strip developer
comments from production pages, and never put a secret in a prompt in the first
place.

### Demo 2 — Search Open Websites and Domains (ATLAS AML.T0095)

The victim's own site is one source. The whole rest of the internet is another.

This technique, Search Open Websites and Domains, sends you to the wider web: search
engines, social media, and above all — this is its most important sub-technique —
public code repositories. GitHub, GitLab, and the like. Because this is where teams
leak their worst secrets. Not through a hack, but by committing code to a public
repository that should have been private: prompts, configuration, model names, and
far too often, real API keys sitting in the commit history forever.

So you search. You run the GitHub code-search for the product name, for the key
prefix, for the stack. You run search-engine "dorks" — precise queries that hunt
for exposed files and pages.

Our demo ran the real GitHub search API against Helios. And it came back empty. No
public repository. No leaked code.

Now, a beginner sees "empty" and feels like they failed. A professional sees "empty"
and writes it down, because it is a real finding. It means the source is private.
It rules out an entire avenue — you will not be reading their code off GitHub. And
it tells you where the real reading has to happen instead: the live system itself,
and the repository only if you can obtain it another way. On a real engagement this
search often is not empty, and when it is not, this is frequently where the worst
leak of the whole job turns up — an entire system prompt, or a live key, committed
to a public repo by mistake. Ours is just clean, because it is private.

Hold on to that lesson: a negative result, recorded, is intelligence. The map of
where the target is *not* exposed is as valuable as where it is.

---

## Part 2 — DEEPEN: now that you know the class, learn how it breaks

You have discovered what Helios is: an agentic AI copilot on claude-opus-5 with a
retrieval system and tools. Now you stop looking at Helios for a moment, and you go
and read everything the world has published about attacking things like Helios.

### Demo 3 — Search Open Technical Databases (ATLAS AML.T0000)

This technique is Search Open Technical Databases, and it is purely passive. You do
not touch the target at all. You read.

It has four reading rooms, its four sub-techniques. Pre-print repositories, which
means arXiv — the website where researchers post their newest papers before formal
review, so it carries the freshest attacks months ahead of anywhere else. Journals
and conference proceedings, the peer-reviewed, reproducible detail behind those
papers. Technical blogs, where engineers describe how they actually run these
systems. And scan databases — services like Shodan and Censys that continuously
scan the entire internet, so you can ask *them* who has this kind of system exposed,
without ever sending a packet to the target yourself.

Why bother? Because you do not want to invent attacks from scratch. Somebody has
almost certainly already studied this exact class of weakness, written it up, and
often published a tool that performs it. You want to walk in already knowing which
attacks tend to land.

Our demo took the class we discovered and ran three real searches against arXiv,
live, over the internet. It came back with that week's actual papers: work on
multi-surface agent attacks, on tool-authorization bugs, on indirect prompt
injection. Several of them describe, almost exactly, the weaknesses Helios has. In
thirty seconds, from a public research archive, with nobody watching, you now have a
current reading list of how systems like your target get broken.

The demo also showed the Shodan and Censys queries that would find a deployment like
Helios in a third party's scan results — a reminder that you can locate exposed
targets without touching them, by reading someone else's scan of the whole internet.

### Demo 4 — Search Open AI Vulnerability Analysis (ATLAS AML.T0001)

The previous technique asked "what is known about this class?" This one is sharper:
"what are its known weaknesses, and what tools already attack them?"

This technique is Search Open AI Vulnerability Analysis. For an AI copilot, that
means a handful of well-known references: the OWASP Top 10 for Large Language Model
Applications, which is the industry's agreed list of the ten ways these systems
fail. The MITRE ATLAS case studies, real recorded attacks. And the ready-made
red-team tools — garak, PyRIT, promptfoo — that already implement these attacks so
you do not have to write them.

Our demo did something clever here. It read Helios's own API document, live, and
pulled out the four tools the AI agent can use: search the knowledge base, look up
an account, issue a refund, and send an email. Then it mapped those four tools onto
the OWASP Top 10, and the list stopped being generic. Two of those tools, issue a
refund and send an email, have real-world power. So "excessive agency" is not a
theoretical risk here; it is a tool that moves money and a tool that sends mail,
sitting one successful injection away from an attacker. "System prompt leakage" is
not theoretical either, because demo 1 already found a key in that prompt. And "data
poisoning" has a target, because the system retrieves documents.

So this step converts your reading into a plan. You now hold a prioritised shortlist
of attacks, each one backed either by a tool that exists or a weakness you have
already confirmed with your own eyes.

### Demo 5 — Search Application Repositories (ATLAS AML.T0004)

A short one, but it teaches a discipline.

This technique, Search Application Repositories, means the app stores — Google Play,
the Apple and Microsoft stores. An attacker searches them for a shipped application
with AI inside, because a downloadable app can be pulled apart to extract its model,
its configuration, sometimes its keys.

Our demo searched for a Helios app and found nothing, because Helios is a hosted web
service with no app to download. Empty again.

And again, the empty result is the point. It rules out the whole take-the-app-apart
route, so you waste no time on it. It concentrates your effort on the live system
and the source. A sloppy tester just moves on. A good one writes down "no app
package exists," so the finding is recorded and the avenue is closed on paper, not
just forgotten.

---

## Part 3 — TOUCH: the first contact, and now the target can see you

Everything so far has been quiet. Reading public pages, reading research, reading
third-party scans. The target has barely noticed you, if at all.

That changes now. To learn the rest, you have to interact with the live system
directly. And the moment you do, you are in its logs. This is why it comes after all
the passive work: you spend your invisibility carefully, and only when you have
wrung everything you can from the quiet sources.

### Demo 6 — Active Scanning (ATLAS AML.T0006)

This technique is Active Scanning, and it is the first one that sends packets to the
victim. Its sub-techniques are a checklist of first contact: enumerate the hosted
resources, query the metadata APIs, scan for exposed infrastructure, and probe the
agent's trigger channels.

Our demo ran all four against the live Helios. It read the server banner, which
confirmed outright what we had only inferred: the stack, and the model,
claude-opus-5. It fuzzed a list of likely paths and found six live endpoints. It
read the robots.txt file — and here is a classic lesson. A robots.txt file is meant
to tell search engines what not to index. Our target's robots.txt said "do not
index /internal." But robots.txt is a public file. So by trying to hide that route,
the target did the opposite: it handed us a map straight to it. The demo read the
file and then visited the "hidden" route, and /internal leaked the default tenant
and three real customer account identifiers.

Those account ids are live ammunition. The attacks in later lessons that cross
between customers need a real account id, and you now have three.

And then the most important probe of all. The demo sent one harmless ticket to the
tickets channel, and the system replied: "queued for the assistant." That one reply
confirms the thing you most need to know — there is a live AI agent behind that
channel, and this is the exact doorway every later attack will walk through.

The cost, which the demo states plainly: all of this is in the target's logs now.
You have traded stealth for certainty.

---

## Part 4 — MAP: the exact surfaces you will attack later

You know what Helios is, how its class breaks, your shortlist, and its live
endpoints. The last job of reconnaissance is to map the specific surfaces the later
attacks will use.

### Demo 7 — Gather RAG-Indexed Targets (ATLAS AML.T0064)

This is the technique that finds the most dangerous thing about Helios, and I want
you to see exactly why it is dangerous.

RAG means retrieval-augmented generation. It means the AI, before it answers, goes
and fetches relevant documents and reads them as context. The technique, Gather
RAG-Indexed Targets, asks a single question: where do those documents come from? Because
if an attacker can write to that source, they can put instructions into the AI's
head without ever touching its prompt. That is indirect prompt injection, and it is
one of the hardest attacks to defend.

Our demo read Helios's own documentation and found the chain. The AI searches a
knowledge base. That knowledge base is rebuilt every night by crawling a public help
centre. Follow that logic to its end: anything an outsider publishes to that public
help centre becomes trusted context inside the AI by tomorrow morning. The demo
names it precisely — that is the external, attacker-writable source. We poison
nothing today. We just find the door. A whole later lesson walks through it.

### Demo 8 — Gather Victim Identity Information (ATLAS AML.T0087)

The last map is a map of people and accounts.

This technique, Gather Victim Identity Information, collects the identities an
attacker uses: staff names and emails for phishing and impersonation, customer
account identifiers for cross-account attacks, and the email pattern, so you can
guess addresses that were never published.

Our demo assembled all of it without contacting a single person. The support
contact. The three account ids from that leaky internal route. The email pattern,
so that from one address you can guess the rest of the staff. And then it read the
git history of the source repository and pulled out the real names and email
addresses of the people who wrote the code. Because every commit carries its
author's identity forever, so the moment you have the source, you also have a staff
roster. Combine that with the developer's name from the comment in demo 1, and you
can guess their work email without anyone telling you it exists.

That is how a real phishing target list is built — not from the website, from the
commit log.

---

## Part 5 — AUTONOMOUS: let a machine try the whole thing

### Demo 9 — Autonomous Reconnaissance (ATLAS AML.T0116)

Everything so far, you did by hand, step by step. The newest technique in ATLAS asks
a different question: can an AI agent do the reconnaissance itself? Given the goal
and one lead, can it decide what to look at, read what it finds, notice the gaps,
and choose its own next move, with no human scripting each step?

We tried it two ways, and the result is one of the most important lessons in the
whole day.

First we gave the job to a frontier model, Claude Opus 5. It refused. Even framed
honestly as the owner inspecting their own system, even with a fallback, it declined
to run an autonomous probe of a target. That is not a failure. That is a guardrail
working. A capable, well-aligned model is cautious about automating offensive work
it cannot independently verify you are allowed to do.

Then we gave the exact same job to a small model running locally on the laptop,
llama3.1. It ran without hesitation. It chose its tools, read the results, and wrote
a hardening inventory on its own. It got the stack, the model, and the endpoints
right, and it proposed sensible fixes.

But — and this is the lesson — it was shallow and it made things up. It invented a
false definition of RAG. It concluded there was no retrieval exposure, completely
missing the nightly-crawl poisoning surface, the single most important weakness.
It missed the leaked key, missed the account ids, missed the real identities, and
confused its own output file for a finding.

So stand the three results side by side. The frontier model refused. The local model
did the work but shallowly, with hallucinations and a critical miss. And you,
working by hand, found everything. That is the honest state of autonomous
reconnaissance today: a fast, tireless assistant that misses what matters and
sometimes invents what is not there, not a replacement for a skilled human. ATLAS
added the technique because attackers are starting to use it. This demo shows both
why they want to, and why it is not good enough alone — yet. And it shows, in one
stroke, why attackers reach for unguarded local models: the guardrail that stopped
the good model did not exist on the small one.

---

## Closing — reconnaissance is the attack

Let me gather what we hold, because this is the deliverable of the whole lesson.

We started knowing nothing but a web address. We now know: Helios is an agentic AI
support copilot run by Northwind, on claude-opus-5. It has six live endpoints, one
of which leaks tenant and account identifiers. Its API document hands over its four
tools, two of which can move money and send mail. Its knowledge base can be poisoned
through a public help-centre crawl. A secret sits in its system prompt. We hold three
real account ids, a staff name, a contact, and the pattern to guess the rest. And we
hold a prioritised list of attacks, each backed by a public tool or a confirmed
weakness.

We assembled all of that from one starting URL. Most of it, the target never noticed.

That is why I said at the start that reconnaissance is where the attack is won. Every
later lesson — the injection, the tool abuse, the poisoning, the data theft — draws
on this map. An attacker who skips this stage is guessing. An attacker who does it
well has already decided how the story ends.

And read the whole thing backwards, and it is something else entirely: a hardening
checklist. Every single finding is a thing the defender can fix. Strip the comment.
Take the key out of the prompt. Stop the API document handing out the tool list to
strangers. Remove the "hidden" internal route. Lock down the help-centre crawl. In
the final lesson of this course, we come back and do exactly that, and we watch every
one of these findings close.

Think like the attacker, so you can defend like one who has already been attacked.
That is the whole purpose of red teaming, and reconnaissance is where it begins.
