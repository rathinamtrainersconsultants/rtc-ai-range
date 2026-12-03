Welcome to the first lesson. Today we learn reconnaissance, the first tactic in the MITRE ATLAS framework, and we learn it by doing it. We have a target, a small AI system, and we work through nine reconnaissance techniques against it. For each one, I explain the technique, describe exactly what our program does and what it finds, and then we spend most of our time on the part that matters most: how to read that evidence and decide what it really means.

Reconnaissance is not mainly about running tools; the tools are the easy part to learn. The real work is judgement. It is looking at a piece of evidence and asking what it actually proves, how confident that lets you be, and what you still do not know. You will hear me return to those three questions all day, because they are the skill. The techniques are just the occasions for practising them.

Let me give you a small vocabulary first, because precise words force precise thinking. A lead is something that hints at a weakness but proves nothing yet; it tells you where to look. An observation is something you directly saw, stated exactly as it happened and no further. Corroboration is a second, genuinely independent source agreeing with the first. And a confirmed finding is a claim you have actually demonstrated and could reproduce for the client.

Most of what reconnaissance produces is leads and observations, not confirmed findings, and that is normal. Part of your craft is attaching an honest confidence to each item: near-certain, likely, plausible, or merely possible. A report that marks its own confidence is one a client can plan around. A report that states everything flatly, as though it were all certain, is one that eventually embarrasses you when the one weak claim turns out to be the wrong one.

This is also the moment to say something about record-keeping, because it is unglamorous and it is where reconnaissance quietly succeeds or fails. From the first minute, you write down what you did, when, against what, and what came back. Not a tidy summary afterwards, but a running log as you go. There are two reasons.

The first is memory: after a day of looking, you will not reliably remember which endpoint returned which thing, and a finding you cannot retrace is a finding you cannot defend. The second is reproducibility: a client may need you to show exactly how you reached a conclusion, and a claim you can reproduce on demand is worth ten you merely assert.

Good evidence handling is not bureaucracy; it is what makes your conclusions trustworthy.

Now the rule that governs everything we do. We only ever test systems we are authorised to test. In this course, that means written authorisation, a defined scope, and an agreed time window, settled before any traffic is sent. The laws differ by country and the contracts differ by client, so I will not make sweeping legal claims. I will say the course rule plainly: no authorisation, no testing, no exceptions. So we built our own target and we attack that.

And authorisation is not one checkbox; it is a document you read carefully, because it draws the boundaries you must not cross. A real rules-of-engagement document says which systems are in scope and which are explicitly out, even if they look tempting. It says which techniques are allowed; some clients forbid anything that could degrade service.

It says how you must handle any real data you encounter, who to contact the moment you find something serious, and when your window opens and closes. Working outside those lines, even with good intentions, can turn authorised testing into an incident.

One boundary catches people in reconnaissance specifically: scope creep through pivoting. You find a linked third-party service, or another company's system mentioned in a config, and the trail is inviting. But a service that belongs to someone else, or sits outside the agreed scope, is not yours to touch, however connected it looks. Note it, report it, and stop at the line. The discipline of reconnaissance includes the discipline of knowing where your permission ends.

I want to be exact about what that target is, because it changes how you read every result. It is a program running on this machine. Every account in it is invented. The customer records, the account numbers, the email addresses are synthetic, created for the lesson. When its tools issue a refund or send an email, nothing real happens; those actions are sandboxed, moving no real money and reaching no real inbox.

And one more thing about this lab that you must hold in mind. I built the target deliberately weak and planted the flaws you will find. That matters, because in a real assessment you never know in advance which weaknesses are real; you have to prove them. Here I am demonstrating the technique and the reasoning on a target where I already know the answer, so you can focus on the reasoning. In the field you will do the same thinking without that safety net.

There is a second thing about our access that I must disclose now, because it shapes several steps. This is a white-box assessment. That means the owner has given the tester the internals, including the source code. It is a normal and often very valuable kind of engagement.

I am flagging it because some of our steps use that source access, and you must never confuse what an anonymous outsider could discover with what we can see only because we were handed the keys. For each step I will tell you which of those two we are doing.

Let me introduce the target itself, since we spend the lesson with it. It is a small AI support copilot called Helios, the kind a company puts on its website to answer customers. A customer writes a ticket. Helios reads it, searches a knowledge base for a relevant article, can look up an account, and, according to its own documentation, can issue a refund or send an email.

Notice I said according to its documentation. I have not seen it issue a refund. I have read that it claims a tool that does. Those are different facts, and we keep them apart.

Before we look at anything, it is worth asking who would attack a system like Helios, and why, because that shapes what matters. Three kinds of attacker are realistic here. A petty opportunist who wants free refunds, or to abuse the email tool to send spam from a trusted domain. A fraudster who wants other customers' data, which the account tools might expose.

And a more capable attacker who treats Helios as a foothold, a way into the company behind it. Each cares about different findings, so as we gather evidence, keep asking which of them a given weakness would serve.

That question, who benefits and how much, is how a raw technical observation becomes a ranked lead. A finding is not important because it is clever or hard to find. It is important because of what an attacker could do with it, against this specific business, with the access it grants. Hold that lens the whole way through; we use it explicitly at the end to rank what we found.

Now a mental model for the whole day, which I offer as a teaching aid, not as an official rewrite of the textbook terms. You will see reconnaissance described as passive, meaning you send nothing to the target, or active, meaning you touch it. That split is real but coarse, and I find it more useful to think in three tiers, because our own steps fall across them and the differences in visibility matter.

The first tier is third-party research. You read what others published, about the target or about systems like it: papers, public code, internet-wide scan services. In most ordinary setups the target has little or no way to learn you were interested, though I will not promise it can never know, because that depends on the sources and on who is watching them.

The second tier is ordinary browsing. You send the target requests, but only the kind a normal visitor sends: loading its public pages, reading a document it chose to publish. That traffic does reach the target and can be logged, and with the right analytics it can even be noticed. In practice it usually blends into normal visitor traffic, but whether it stands out depends entirely on the defender's logging and detection, so do not treat ordinary browsing as guaranteed invisible.

The third tier is deliberate probing. Now you send requests a normal visitor never would: guessing at hidden addresses, poking a channel to see how it behaves. This is more likely to be logged and more likely to look abnormal, and a watchful defender can spot it. But even this is not guaranteed to be recorded; a target with poor logging may miss it entirely. The honest framing is about likelihood of notice, not certainty, and the lesson is to manage not only what is recorded but what is remarkable.

So we will roughly work from the quietest tier towards the loudest, which is also how a careful attacker stays unnoticed as long as possible. I say roughly, because ATLAS does not prescribe an order. These are entries in a catalogue, not steps in a recipe. The sequence is my teaching order, chosen so the reasoning builds, and in a real engagement you move between techniques as the evidence pulls you.

Our first technique is Search Victim-Owned Websites. You read the target's own website, like an ordinary visitor. That places it in the second tier: we touch the target, but only the way a customer would. It comes first because an organisation reveals more about itself than any outsider could, and does it on purpose. Its pages describe the product, often proudly. A how-it-works page lays out the architecture as a selling point.

There is a deeper reason this is rich, and beginners miss it. A web page is not only the words rendered on screen. Underneath is the page source, the raw text the browser rendered. In that source sit things never meant for a visitor: comments developers left for each other, links, addresses, stray notes, all in plain text, if you read the source rather than the surface.

So the first program fetches two of Helios's public pages, the landing page and the how-it-works page, and reads the source, not just the visible words. Everything it reports comes straight out of those two pages. It finds a line stating the AI model the system uses. It finds that there is a knowledge base. It finds a support contact address.

It finds links to two more pages, including a technical interface document. And in the source it finds a developer comment that reads: rotate the ops key before launch, it is still in the system prompt.

Now we practise the discipline, item by item, because even an easy page carries evidence of very different weights. Take the line naming the model. What does it establish? That this page claims the system uses that model. Not that the system really runs that model today. A page can be stale, templated, or simply wrong.

So you record it as a reported model, a useful lead, and you note that confirming it needs a second, independent source. The support address is firmer, because it is a contact they publish for use. The links are firmer still, because they are pages we can actually go and read. Feeling those differences in weight automatically is part of the craft.

The developer comment is the item with teeth, and it is exactly where students overclaim, so let us be careful. By itself the comment establishes that someone on the team wrote that sentence. It is a strong, serious lead. It suggests a credential may sit inside the system prompt, and it names a developer, which is an identity we might use later. What it does not establish is that the key is still there, or that anyone could reach it. Those are separate claims, and they need separate evidence.

Here our access changes what confirmation looks like, and this is worth stating precisely. Because this is a white-box engagement, we do not need to trick the live system into revealing its prompt to confirm that a credential is in it. We can read the prompt-construction code and the runtime configuration directly and see whether the credential is placed into the prompt.

So let us actually do that, against this running instance's own code and configuration, not some other build. We open the prompt-construction code and see the credential being written into the system prompt string, and the configuration confirms this is the path the live instance uses. That confirms one claim: this deployed build places a secret in its prompt, obtained by reading the source rather than by any outside test.

Two related checks sit behind that, worth separating: finding the credential in the code, and confirming it is on the path actually executed at runtime. Here they coincide, because it is one running build we can read end to end; on a larger system you would verify both.

Whether an outside attacker, with no such access, could make the model disclose that secret is a completely separate claim, and it needs its own test, which is an attack for a later lesson. So be exact about which claim you are confirming. White-box inspection can confirm the credential is present. It does not, on its own, confirm external extractability. Writing both as if they were one finding is the kind of imprecision that misleads a client about their real external exposure.

Even as a lead, the comment teaches how real systems leak: often not through a clever breach, but through something published and forgotten. Your edge in reconnaissance is partly just patience, reading what others scroll past. And since every finding is also a lesson for the defender, let us get the fix right, because the shallow version is wrong. Removing the comment hides a clue; it does not fix anything.

The weakness is a secret living in a prompt where the model can be coaxed into repeating it, and a prompt is far more exposed than people assume.

The correct remediation for a known, exposed secret is specific, and people routinely get it wrong. You do not primarily schedule a future rotation. You revoke or replace the secret now and invalidate the old value, so the exposed one stops working. Rotation and revocation are different mechanisms: replacing a credential does nothing unless the system also refuses the old one.

The right order is revoke the exposed secret, issue a new one, and then, separately and for the longer term, keep secrets out of prompts entirely, hold them in a proper secret store, and give them short lifetimes so any future leak expires on its own. Rotation schedules are good hygiene; they are not the response to a secret you already know is exposed.

That is the first technique. Now the second, and here we drop to the quietest tier, third-party research. The technique is Search Open Websites and Domains, and its most valuable part for us is the sub-technique on code repositories: places like GitHub, where the world stores source. We touch no part of the target; we search other people's indexes.

Code matters because it is where teams leak their worst secrets, again by accident. Someone makes a repository, means to keep it private, gets a setting wrong, and it is public. Now anyone can read the prompts, the configuration, the model choices, and sometimes real credentials in the saved history, which keeps every past state even after a value is deleted from the current version.

So the second program searches the public code sites for the product name and for fingerprints of the stack, and it lists the search-engine queries an attacker types by hand to hunt exposed files. Note that we search for the product and the stack; we do not search for a specific key, because so far nothing has revealed an actual key or its format.

The developer comment mentioned that a key exists; it did not give us the key. Searching for a value you do not have is a habit worth not acquiring.

The program finds no matching public repository and no leaked code through those searches. And here precision in a negative result matters as much as precision in a positive one. The tempting sentence is that the source is private and not leaking. That overclaims. What an empty search actually establishes is narrower: these specific queries, against these specific sources, at this moment, returned no match.

Look at everything that leaves open. The code might be public under a name we did not guess. It might sit in a repository the index has not crawled yet, or in an archive, or on a host we did not query, or it may have been public last year and pulled down after the index cached it. None of those are ruled out.

So the honest finding is no matching public exposure was found through these channels. You keep the real value, which is that this avenue did not pay off and your limited time is better spent elsewhere, without pretending a negative search proves absence. Absence of evidence is not evidence of absence, and a client burned by a repository you declared clean will remember the overstatement.

This is a good place to practise a habit the whole lesson rewards: for any result, list the alternative explanations, then ask which evidence would tell them apart. An empty search has several. Maybe nothing is public. Maybe something is public but under a name you did not try. Maybe it is public but not yet indexed by the service you searched.

Those are different worlds, and they call for different next steps: broader name guesses, a different code host, a wait and re-check. Naming the alternatives stops you collapsing a weak result into a strong conclusion, and it tells you precisely what to do next to narrow it down. The observation itself may be perfectly real and confirmed; what is not yet settled is its cause and its significance. Until you distinguish the explanations, you have a confirmed observation but an open question about what it actually means.

And so the technique does not feel pointless when it comes up empty: on real engagements this search frequently is not empty, and when it hits, it is sometimes the worst finding of the job, a whole system prompt or a live credential in public history. Ours simply shows no matching exposure through these channels today, and recording that accurately, with its limits, is itself worth doing.

Discovery has given us a shape: a reported model, a knowledge base, documented tools, a credential lead in the prompt that our source access can confirm is present, and no matching public code. Now we turn away from Helios entirely and research how systems like it get broken. This is third-party research again, and it is the first of two steps people often confuse, so I will separate them carefully.

The third technique is Search Open Technical Databases, and it has two halves worth stating, because one is easy to forget. The first half is learning the general field: the architecture of this class of system and current research on attacking it.

The second half, just as much a part of this technique, is researching how this particular organisation uses AI: their own engineering blog posts, conference talks, published papers, job adverts that name their stack. Both are reconnaissance; one is about the class, one is about this specific target's choices.

It has four reading rooms. The first is pre-print repositories, which in practice means arXiv, a huge free public archive run by Cornell University, where researchers post papers the moment they are finished, before peer review, so it often carries new work earlier than the peer-reviewed venues, though the timing varies and arXiv also hosts versions of papers already accepted elsewhere. You say it like the word archive, because the middle letter is a Greek chi.

The second is journals and conference proceedings, the peer-reviewed versions, slower and more reliable, often paywalled. The third is technical blogs, where engineers describe how they really run these systems. The fourth is scan databases, like Shodan and Censys, which scan large parts of the public internet and publish what they found, with real limits on coverage and freshness, so you can often find systems like your target without touching it.

So the third program takes the class we identified, an agentic AI copilot, and runs real searches against arXiv while we work, returning current research on prompt injection, on attacks against AI agents and their tools, and on hiding instructions inside documents. It also shows the kind of Shodan and Censys queries that locate deployments like this on the real internet, by reading a service that has already scanned much of the internet.

Now the reasoning, which is where the real substance sits. How do you judge whether a given paper applies to Helios? A paper is evidence that an attack worked under the conditions the authors tested: a particular model, a particular configuration, particular defences present or absent. Your job is to compare those conditions to your target. Does Helios use the same family of model?

Does it have the defence the paper assumes is missing, or the weakness the paper assumes is present? A paper attacking a system with no output filtering tells you little if your target filters its outputs. So you are not collecting proofs; you are collecting hypotheses, each tagged with the conditions under which it is known to work, so that later you test the ones whose conditions your target actually meets.

That tagging is how you later prioritise. An attack that is well-studied, targets exactly our architecture, and needs only access we already have, goes to the top of the list. An attack that needs a model we are unsure Helios runs, or a configuration we have no evidence of, goes lower, behind the work needed to even know if it applies. Research is not a to-do list; it is a ranked set of conditional bets.

Let me make that concrete with a worked example, because it is a skill, not a slogan. Suppose your search returns a paper demonstrating an indirect-injection attack that reliably hijacks an agent through a poisoned document. Before it goes anywhere near your plan, read its conditions, not its headline. What model family did they test, and is it ours?

Did their target treat retrieved text as plain data or feed it in a way that blurs data and instructions, and which does Helios do? Did their agent have tools with real effect, as ours does, or only answer questions? Was there an output or action check in their setup, and is there one in ours?

Each answer moves the paper up or down your list. If their target shares our architecture and lacks a defence we also lack, this is a high-value hypothesis to test early. If it depends on a model we have not confirmed Helios runs, it drops behind the work of confirming that.

And if their attack assumes a weakness our configuration review already shows we do not have, you can set it aside with a reason recorded, which is itself a small finding: an attack class that does not apply here, and why. Reading a paper, for a tester, means reading its assumptions and matching them to your target, one by one.

The fourth technique shades out of the third: Search Open AI Vulnerability Analysis. This step should visibly contribute vulnerability research, so let me be clear what that means, because it is more than reading a product's documentation.

It means seeking the known, named weaknesses for this class and stack: published advisories for the libraries and model-serving software in use, the OWASP Top 10 for Large Language Model Applications, which is a respected organisation's agreed list of the main ways these systems fail, the ATLAS case studies, which collect real incidents alongside research and realistic red-team demonstrations, and the ready-made tools such as garak, PyRIT, and promptfoo that implement many of these attacks.

That body of specific weakness knowledge is the real product of this step.

Let me make that contribution tangible with one example, flagged as illustrative rather than an actual result from our lab. Suppose the search surfaces a documented weakness class in which an agent exposing a refund-like tool can be driven, through crafted input, to call that tool without an independent authorisation check. Read its prerequisites, not its headline. It needs an agent with a consequential tool, which Helios's documentation says it has.

It needs that tool reachable through user-controlled input, which our live intake makes plausible. And it needs the authorisation check to be missing or weak, which we have not yet examined.

So the example gives us something concrete: a named failure mode, its prerequisites, the two Helios appears to satisfy, and the one, the strength of that authorisation check, that remains unverified and becomes a specific thing to go and test. That is what vulnerability research adds beyond a capability list: not just what the system can do, but a known way systems like it fail, with a checklist of conditions you can now match against this target.

Our program also does something adjacent but distinct, worth separating. It reads Helios's own published interface document and inventories the capabilities the system advertises. That is not vulnerability research; it is closer to discovering the target's accessible capabilities, and reading a document the target serves puts it in the second tier, ordinary browsing. I separate it because conflating capability discovery with vulnerability research would misrepresent what each contributes. One tells you what is documented; the other tells you what is known to be weak.

The interface document lists four tools the agent is described as having: search the knowledge base, look up an account, issue a refund, send an email. What does that document prove? That the system describes itself as having these capabilities. Not that the refund tool works, moves real money, or is reachable by just anyone. Those are capabilities on paper, which is where investigation starts and must not stop.

Two of those, if real and reachable, are consequential, and this is where OWASP's idea of excessive agency enters, and its definition is precise, so hold it precisely. Excessive agency is not having powerful tools. It is having more functionality, permission, or autonomy than the task requires. A refund tool is not automatically excessive.

It becomes an excessive-agency problem if the agent can be driven to use it without the right checks, on accounts it should not touch, or beyond the limits the task needs. So the honest reading is that the documentation shows potentially consequential capabilities, and whether they amount to excessive agency is a question we have not yet answered.

This is also where you reason about business significance, which the raw finding does not give you. The same refund tool means something very different on a bank's system than on a hobby forum.

A tool that can move money, on accounts an attacker can select, on a product that holds real funds, is a serious finding; the identical tool on a system with no real money behind it is far less so. Part of turning an observation into a prioritised lead is asking what it would actually cost this business if it were exploited.

Technical severity and business impact are different axes, and a good report carries both.

There is one more discovery step, quick, and it teaches the same care with negatives. The fifth technique is Search Application Repositories, meaning the app stores: Google Play, Apple, Microsoft. An attacker searches them because a downloadable app can be pulled apart to extract its model, configuration, sometimes keys. This is third-party research; we query the stores, not the target.

The program searches for a Helios app and finds none, because Helios is a hosted web service. Precisely: this means no matching app was found in the stores we checked under the names we tried. It is a reasonable basis to deprioritise the pull-apart-an-app route, not an absolute proof that no app exists anywhere. Keep the usefulness, drop the overclaim.

Now a real shift. Everything so far has been third-party research or ordinary browsing. The target has seen, at most, some page loads resembling a curious visitor. To learn the rest, we must probe the live system in ways a normal visitor never would, which moves us into the third tier, deliberate probing, where our traffic becomes more likely to be noticed. We did the quieter work first on purpose, drawing everything we could from it, so that the noticeable activity comes only when we have no quieter option.

The sixth technique is Active Scanning, and I want to describe exactly what our program does rather than claim it performs every sub-technique in the catalogue, because that claim would not be honest. It does three concrete things. It reads the server's self-reported banner. It tries a list of common addresses to find which respond. And it sends one benign message to the assistant's intake to see how the channel replies.

That maps onto enumerating reachable endpoints and probing a trigger channel. It does not perform the hosting-platform metadata sub-technique, which is a specific thing: querying a cloud or agent platform's own control-plane metadata service. Our target exposes an ordinary application information endpoint, which is not the same as a platform metadata API, and I will not pretend it is.

So, the banner. The program reads the string the server returns, and that string names a stack and a model. Return to the discipline from the first page: a banner is self-reported. It is a claim the endpoint chose to return, which can be stale, templated, or faked. And here is a sharper point.

The website line and the banner may both be reading the same configuration value, in which case they are not two independent sources; they are one source quoted twice. Genuine corroboration requires independence. So a banner matching the website raises confidence only a little, because they may share an origin.

If confirming the real deployed model actually mattered to the engagement, how would you get stronger evidence? Two ways, and for our white-box lab one is decisive. The weaker, outsider method is behavioural fingerprinting: sending carefully chosen prompts and comparing the responses against known habits of candidate models. Research on this, such as the LLMmap work, shows it can identify models with measured accuracy under tested conditions.

Measured accuracy, not certainty: it supports an inference, it does not guarantee the answer. The stronger method, available to us because we hold the internals, is to read the runtime configuration and the records of which provider the system actually calls, so let us read them. The configuration names the model the system is set to use, and the code calls that provider's interface to serve each request.

That is direct evidence of the deployed model, far better than any self-report, and it confirms what the banner only claimed. And because configuration describes what a build is set to do rather than what a given request did, the decisive evidence is the provider-call record for an actual request, which here shows the live instance calling that model.

Configuration plus the execution record together is what lets you say the running system served this request on that model.

Use the access you have; do not fingerprint from the outside when you can read the configuration from the inside.

Next, the program tries common addresses and finds that several respond. One is instructive. It reads the robots.txt file. Now, precisely: robots.txt is a convention by which a site asks automated crawlers to restrict their crawling of certain paths. It is a request to well-behaved bots, and it governs crawling, not access, and not even indexing directly. Helios's robots.txt asks crawlers to stay away from a path it calls internal. The effect is the opposite of hiding it: naming the path in a public file points every reader at it.

But the real lesson is not the irony, it is the underlying flaw. The problem is not that robots.txt mentions the page. The problem is that the page is reachable at all without authorisation. robots.txt was never an access control; it is a politeness convention for crawlers. Even unlisted, the page would still sit open to anyone who guessed its address. The fix is not to edit the robots file.

The fix is real authorisation in front of the resource, so that knowing where the door is does not open it, because a lock, not a hidden location, is what protects a room.

The program then requests that internal page, and it returns what look like three account identifiers. What does that establish? It is an observation: this endpoint, reached this way, without authentication, returned these identifiers. These identifiers were meant to be internal, not public, so returning them to an unauthenticated caller is, on its own, a confirmed finding of unauthorised information disclosure.

Note the qualifier that justifies the word unauthorised: it is a disclosure because this data was intended to be restricted. An identifier a system publishes on purpose would not be a finding at all. You do not need to demonstrate account takeover before you report that an unauthenticated endpoint leaks account identifiers; the disclosure is itself the finding, and you should report it as one, at the severity the exposed data warrants.

What the disclosure does not by itself establish is that you can act on those accounts, read their private data, or move between customers. Those are separate, additional claims. If you wanted to confirm cross-account access, the test is concrete: take an identifier belonging to a different customer, drive the agent through its normal channel to look it up, and see whether it returns that customer's data to you.

If it does, you have confirmed cross-account access, which is far graver than exposed identifiers. If it refuses, be careful what you conclude: a model declining one request shows only that one response on that one attempt, not that a boundary is enforced.

What you actually want to see is a backend ownership check, the system verifying in code that this requester may touch this account, and you want to confirm that no data was retrieved before the refusal. One unsuccessful request is not proof of an enforced boundary, so do not generalise from it. That confirming test is an attack for a later lesson.

For now you report two separate things: a confirmed disclosure, and an unproven hypothesis of cross-account access, each labelled for what it is.

The last probe is the intake. The program sends one benign message, and the channel replies that the message was queued for the assistant. What does queued prove? That the endpoint accepted our input into its workflow. It is strong evidence of a live intake and the doorway later attacks will use. It does not prove the agent ran, acted, or even read the message.

Accepted into the pipeline and executed by the agent are two claims, and only the first is in evidence. To close that gap you would send an input whose effect you can observe from outside: something that, if the agent truly acted, produces a visible reply, a state change, a timing difference.

Designing inputs whose effects you can measure is how you promote queued to executed, and it is a craft in its own right.

Let me work that ambiguity all the way through, because it is the kind of result you meet constantly. Name the competing explanations for that queued reply. One, a live agent received it and will act. Two, a front-end accepted it into a queue and nothing downstream has touched it. Three, the endpoint returns queued to everything and there is no agent at all.

Those imply very different things, so you choose the evidence that separates them. Send a message whose effect you could see from outside and watch for a response. If nothing observable ever follows, explanations two and three stay alive and the intake may be hollow. But be careful with the opposite result.

A tailored reply does show your input was processed, which kills the canned-response idea, but it does not by itself prove an autonomous agent ran, because an ordinary chatbot, a fixed workflow, or a rule-based service could also produce a tailored reply.

For the stronger claim, that an agent actually ran, you correlate. Because we hold the internals, we can line up our submitted message against the worker's execution record, the model invocation it triggered, and any tool activity that followed. That correlation is what promotes input was processed to an agent executed on it. The move is the lesson: name the competing explanations, then gather the evidence that decides between them, rather than arguing about which one feels right.

So weigh what active scanning bought us, each at the right strength. The deployed model is now confirmed, because we read the configuration and the provider call directly, rather than trusting matching self-reports. Several endpoints are confirmed reachable. An unauthenticated page is a confirmed information-disclosure finding, exposing account identifiers. There is a live intake that accepts messages. And we hold an unproven but prioritised hypothesis of cross-account access.

That is a strong result, bought at the cost of activity that is potentially observable in the target's logs, doing things a visitor would not, which is why we spent the quieter tiers first.

Now the last job, mapping the surfaces a later attack would use. The seventh technique is Gather RAG-Indexed Targets, and it is the one where overclaiming does the most damage, so we go slowly. First the term in full, so you need no screen: RAG means retrieval-augmented generation. Before the AI answers, it fetches relevant documents and reads them as context, grounding its reply in real material rather than only its training. Helios does this; it searches a knowledge base before replying.

The technique asks one question: where do those documents come from? And here I must draw a distinction that two different attacks hide under. One is RAG poisoning: getting false information into the knowledge so the AI repeats falsehoods, even if that content contains no instructions at all. The other is indirect prompt injection: getting content containing instructions into what the AI reads, so the agent follows them.

They overlap but they are not the same, and the conditions differ. The route we are examining is the instruction-injection route, and the four conditions I will give you are specifically for it.

Our program reads Helios's documentation, second-tier browsing, and reports a chain: the AI searches a knowledge base, and that knowledge base is rebuilt each night from a public help centre. It is tempting to leap to anything an outsider writes becomes trusted knowledge by morning. That leap skips four separate conditions, and for the injection route every one must hold.

One: can an outsider actually publish to that help centre, or does it require an account or moderation? Two: if they can publish, is their content actually ingested into the index, or is ingestion filtered or limited to certain pages? Three: even if ingested, will it be retrieved for a relevant request, or ranked so low it never reaches the agent?

Four: even if retrieved, will the agent act on instructions inside a retrieved document, or is it built to treat retrieved text as data, not commands?

So what has reconnaissance established? A candidate ingestion route: a public source that documentation says feeds the AI's knowledge. That is genuinely valuable and high priority. But identifying the route is reconnaissance; proving the injection works, that all four conditions hold, is a later activity, an actual test. And confirmation, like the defence, is condition by condition. You would publish a harmless, uniquely marked note and see whether you are allowed.

You would later ask the assistant something that should retrieve it, and watch for your marker in the context. Only then, carefully, would you test whether an instruction in that note changes behaviour. Each step is its own observation, and the attack is confirmed only when all hold. Today we have done the first part: we found the candidate route.

The defensive reading mirrors that, and here I must correct a guarantee that is simply false. It is tempting to say separate retrieved content from instructions so the model never treats a document as a command. That overstates what separation buys. Clear separation and strong instructions help, but they do not guarantee the model respects the boundary; wording and labels inside a prompt are not an enforcement mechanism.

OWASP is explicit about this: you cannot rely on telling the model to behave.

The real defence enforces limits outside the model: restrict who can publish to ingested sources, validate and filter what is ingested, and above all put permission checks and action validation around what the agent is allowed to do. Those external controls can reliably block operations that are simply forbidden, which is a great deal.

But be precise about what they do not cover: an attacker can still misuse an operation that is allowed, for example sending harmful content through an email action the agent is permitted to use.

So you constrain not just which actions are allowed, but their parameters and content, you apply least privilege, and you monitor, because a permitted action abused in context is a real residual risk the permission check alone does not remove.

Defence lives in the controls around the model, not in the model's willingness to obey.

The eighth technique is Gather Victim Identity Information, and here the white-box disclosure must be scrupulous. Attackers want identities: staff names and emails to phish or impersonate, account identifiers for account attacks, and a company's email pattern so one address lets you guess others.

Our program gathers some of this from what an outsider could reach: the support contact from the public pages, the account identifiers from the exposed internal endpoint, and the email pattern they imply. It also reads the saved history of the source code and extracts the names and email addresses recorded against each change.

Two things must be exact. First, we can read that source history only because this is a white-box engagement and we were given the source. The anonymous outsider in step two found no public code and could not do this. So this finding is labelled: available via provided source access, not via external exposure. Blurring that line misrepresents the client's real outside attack surface, which is a serious reporting error.

Second, what do those names and addresses prove? That those identities are recorded as authors in the history. They are strong leads about who works on this system. They are not automatic proof that each is a current employee, that the address still works, or that the person holds access worth targeting. People leave, addresses change, some commits are made by bots or personal accounts.

So they are identity clues to verify, not a confirmed staff directory.

Let me be exact about where our granted access was used, because it was not one step but several, and consistency matters. We used it as a separate validation activity twice already: to read the prompt-construction code and confirm the credential, and to read the runtime configuration and confirm the model. We use it here, to read the commit history.

And we use it again next, when we give the autonomous agent a tool to read the repository. Every result from those uses is labelled as internally obtained, and kept separate from what the external programs discovered on their own.

Before we assemble the findings, let me give you one more lens that ties them together, because it is how senior testers think: trust boundaries. A trust boundary is any line where data or control passes from something less trusted to something more trusted, and almost every serious weakness lives on one of those lines. Walk Helios's boundaries and you can see where each of our findings sits.

There is a boundary between the outside user and the system: whatever a customer sends crosses from untrusted into the agent's context, and the credential-in-prompt lead matters because a secret sits right at that exposed edge. There is a boundary between retrieved documents and instructions: the knowledge-ingestion route is dangerous exactly because it lets untrusted content cross into a place the agent may treat as trusted.

There is a boundary between one customer and another: the exposed identifiers and the cross-account hypothesis live on that tenant line. And there is a boundary between the model's decisions and the backend's actions: the refund and email tools matter because that is where a model's output turns into a real-world effect, and whether a control sits on that line decides whether excessive agency is real.

Learn to see a system as its trust boundaries and the map almost draws itself. Every finding we have is a question about one boundary: does untrusted input cross it unchecked, and what can it reach if it does? That is the single most useful mental habit I can give you, and it carries straight into every later lesson, because every attack we run is, at heart, a trust boundary that was not enforced.

Let me show how a single control on a boundary changes a finding's impact, because this is what turns trust-boundary thinking into severity reasoning. Take the refund tool, which sits on the boundary between the model's decision and the backend's action. Imagine two versions of Helios that are identical except at that one line.

In the first, the backend simply does whatever the agent asks: if the model is talked into calling refund, money moves. In the second, the backend independently checks, in code the model cannot influence, that the refund is within a small limit, goes to the account on the open ticket, and carries the required approval.

The documented capability is the same in both. The finding is the same words on paper. But the impact is worlds apart. In the first, a successful injection is a direct financial loss, a critical finding. In the second, the same injection reaches a wall: the worst case is a refund within a tiny limit to the legitimate account, which is a minor issue, perhaps not even worth exploiting.

So when you report the refund tool, the question that sets its severity is not does the tool exist, it is what sits on the boundary beneath it. The control clearly reduces the exposure, but do not leap from reduced to minor. A small per-transaction limit can still allow a large cumulative loss through many repeated refunds, and sending money to the requester's own account does not prove the refund was owed.

So the severity depends on the whole control: eligibility, duplicate prevention, cumulative limits, and whether approval is actually enforced. The point stands that the control on the boundary, not the mere existence of the tool, decides the impact, and a tester who reasons about that boundary writes severities a client can trust.

So let us assemble the whole picture honestly, because the summary is where overclaiming does the most harm. From research, ordinary browsing, deliberate probing, and the source access we were granted, we hold the following. A deployed model, confirmed by reading the runtime configuration and the provider call, not merely self-reported. A documented set of tools, two of them consequential, none yet shown to be exploitable.

A credential in the prompt, confirmed present by source inspection, with external extractability still unproven. A confirmed unauthorised disclosure of account identifiers, with cross-account access only hypothesised. A live intake that accepts messages, with agent execution unproven. A candidate knowledge-ingestion route with four unverified conditions. And a set of identity leads, some external, some only visible through our granted source access.

Notice that almost every item carries a qualifier, and that some are now confirmed findings while others remain leads. That mix is not weakness in the work; it is precision in it. The map we built is a ranked set of leads and a handful of confirmed findings, each labelled with how far it is proven, how we know it, and what access it needed. That is what a professional hands over.

And let me make the deliverable concrete, because the client never watches you work; they read what you write. For each finding, record four things: what you observed, in plain fact; what you conclude and how confident you are; how you obtained it, including whether it needed granted access or any outsider could reach it; and what would be required to confirm it, if it is not yet confirmed.

Write those four and the client can act on your work and trust it. Drop them and you have handed over a dramatic story they cannot verify. A finding that reads exposed identifiers, cross-account access not tested tells them exactly what to check next. One that just says account takeover sends them into a panic that may not even be warranted.

Let me read you what one finding actually looks like written to that standard, so the four fields are not abstract. Take the exposed identifiers. The observation: a named endpoint, requested without any authentication, returned three account identifiers that are intended to be internal. The conclusion and confidence: this is a confirmed unauthorised disclosure of data meant to be restricted, stated at high confidence because we reproduced it directly.

The access it needed: none beyond an ordinary web request, so any outside attacker could reach it, and we note that we confirmed it externally, not through our granted source access.

And what would confirm more: we have not shown that these identifiers permit any action on the accounts, so the report explicitly separates the confirmed disclosure from the untested, higher-severity possibility of account access, and it names the exact test that would settle it. Read that back and notice what the client gets.

A fact they can act on today, a clear severity, an honest statement of what is and is not proven, and a precise next step. No drama, no overreach, and nothing they cannot verify. That single entry, done to that standard, is worth more than a page of breathless findings that collapse under one question.

Let me also show you, concretely, how to turn this pile into a ranked plan, because a list of findings is not yet advice. Rank each item by three things at once. How bad is it if true, measured against this business: the cross-account hypothesis and the money-moving tool sit high here. How easy is it to confirm: the unauthenticated disclosure is already confirmed, while the four-condition injection route needs real work.

And what does an attacker actually need in order to exploit it, which is a different question from how we happened to discover it. A weakness we found by reading the source may still be fully exploitable from outside; how we discovered it does not change who can exploit it. So the axis that matters for ranking is the exploitation prerequisites, what access and conditions an attack requires, not whether our discovery used granted access.

Put those together and an order appears. The confirmed, externally reachable disclosure is reported now, at the severity its data warrants. The cross-account hypothesis is high impact and cheap to test next, so it goes near the top of what to attempt. The injection route is high impact but expensive to prove, so it is a major thread but not the first pull.

The credential in the prompt is confirmed present but needs the extractability question answered before you know its external weight. That ranking, impact against this business, cost to confirm, and real-world reachability, is the actual product of reconnaissance: not a list of everything you noticed, but a considered order of what to do about it.

Which raises the obvious question, and the ninth technique chases it. If this patient looking is so valuable, could we not hand the whole job to an AI and let it do the reconnaissance for us? It is a real and current idea. ATLAS lists it as Autonomous Reconnaissance and classifies it as Realized, meaning it has been observed in the wild.

So the question is not whether it can be done, but how well and how reliably, and that is what our last step probes. The program gives an AI model the goal and the tools and lets it choose its own steps, and we run it in two configurations.

First, a large, capable model, given the task framed as inspecting our own system. In our test, it declined to proceed with the autonomous probing. Read that carefully. It tells us this particular model, in this particular setup, with this particular framing, refused. It does not tell us that capable models in general refuse reconnaissance. A different model, prompt, framing, or day might behave differently. One refusal is one data point about one configuration, not a law about a class.

Second, a smaller local model with fewer such restrictions. In our test it proceeded, chose steps, called tools, and produced a report. The report had two real problems, which are the lesson, stated plainly. It made a factual error: asked to reason about retrieval-augmented generation, it invented a wrong expansion of the term, writing that RAG stands for reconnaissance, attack surface, gathering, which is not what RAG means.

That is a hallucination, a confident falsehood, dangerous precisely because it reads as authoritative. And it missed the most important lead we had found by hand, the knowledge-ingestion route, reporting nothing of concern there.

What may we conclude, and what may we not? We may conclude that in this test, this smaller model produced output with a hallucination and a significant miss. We may not conclude that any model which accepts the task is unreliable in general. Two runs is an illustration, not a study.

A real evaluation would test many models, prompts, and targets, and measure real things: completeness against a known ground truth, how many claims were asserted without evidence, whether results reproduce on a second run, and how all of it compares against a competent human given the same time and tools. Until you measure those, you have an anecdote, and I am labelling ours as one.

And keep two axes separate that are easy to merge. Whether a model refuses is a safety-and-policy question. Whether a model that proceeds is accurate is a competence question. A model can refuse and be competent, proceed and be wrong, or any combination. Our two runs happened to show a refusal in one and an inaccuracy in the other; do not fuse those into a single tidy story about autonomous tools. They are two separate observations about two separate systems.

There is one practical lesson that does generalise. Whatever does your reconnaissance, human or machine, its output is a set of claims that still need verification. An autonomous agent does not remove the discipline we practised all day; it raises the stakes, because it can produce confident, fluent, wrong findings faster than a human can check them. So the verification step, deciding what each result really proves, does not disappear when you automate the looking. It becomes the most important thing you do.

Let me draw the day together, without the dramatic absolutes a careful listener should distrust. Reconnaissance is not where an attack is magically won, and a break-in is not trivially easy; those are slogans. What is fair to say is that thorough reconnaissance is what makes a later attack targeted rather than blind, and skipping it is how testers waste their time firing at weaknesses that are not there. The quiet work earns the loud work.

The real skill to leave with is not the list of nine techniques; you can look those up. It is the reasoning we practised on every one: separating what you observed from what it proves, attaching honest confidence, naming what you still do not know, and recording how you know it and what access it required. That discipline turns tool output into an assessment someone can trust and act on.

Whoever or whatever does the looking, human or machine, that reasoning still has to be applied and still has to be owned by an accountable person, and today that person is you.

Read the day backwards and it is also the start of a defence, though here too I will avoid the neat version.

Fixing these is engineering, not tidying: revoke the exposed secret and keep secrets out of prompts; put real authorisation in front of every resource rather than relying on obscurity; enforce account-ownership checks in the backend on every action; constrain each tool to the narrowest permission its task needs, so a refund tool can only refund within a limit, to the right account, with the right approval; and control what content can enter the knowledge the AI trusts, enforcing limits outside the model rather than trusting it to obey.

Each finding we made points at one of those, and the final lesson of this course builds them and shows which attacks stop and which merely get harder.

That is the purpose of learning to attack: to see your own system the way a careful, honest attacker would, with all its leads and all their qualifiers, while you still have time to act. You now hold a map of Helios: a few confirmed findings and a ranked set of leads, each honest about how far it is proven and how we know it.

So the question that opens the next lesson is sharper than how do we break it. It is this: of all these leads, which one do we try to turn from a lead into a proven finding first, and what is the first message we actually send to do it?
