Welcome to the first lesson. Today we learn reconnaissance, the first tactic in the MITRE ATLAS framework, and we learn it by doing it. We have a target, a small AI system, and we will run nine programs against it, one for each reconnaissance technique. For each one, you will see the technique explained, watch it run, and then spend most of our time on the part that actually matters: how to read what it found.

That last part is the heart of this lesson, so let me say it plainly before we start. Reconnaissance is not really about running tools. Anyone can run a tool. Reconnaissance is about judgement. It is the discipline of looking at a piece of evidence and asking three questions. What does this actually prove? How confident can I be? And what do I still not know? Most of today is those three questions, asked again and again. 

Let me give you a small vocabulary, because precise words force precise thinking. A lead is something that suggests a weakness but proves nothing yet; it tells you where to look. An observation is something you directly saw happen, stated exactly as it happened and no further. Corroboration is a second, independent source agreeing with the first, which raises your confidence. And a confirmed finding is a claim you have actually demonstrated, that you could reproduce in front of the client.

Most of what reconnaissance produces is leads and observations, not confirmed findings. That is normal and it is honest. A useful habit is to attach a rough confidence to each item as you record it: is this near-certain, likely, plausible, or merely possible? A report that marks its own confidence is one a client can actually plan around. A report that states everything flatly, as if all of it were certain, is one that will eventually embarrass you.

First, the rule that separates a red teamer from a criminal. Everything we do, we do against a system we are allowed to test. In real work that means a signed authorisation, a defined scope, and a time window, all agreed in writing before a single packet is sent. Testing someone's system without that is a crime, not security work. There is no grey area here, and no finding is worth your freedom.

So we built our own target, in a lab, and we attack that. I want to be precise about what that lab is, because it changes how you should read everything today. The target is a program running on this machine. Every account in it is invented. The customer records, the account numbers, the email addresses are synthetic, made up for the lesson. When its tools issue a refund or send an email, nothing real happens; those actions are sandboxed, they move no real money and reach no real inbox.

And one more thing about the lab you must keep in mind. I built this target deliberately weak. I planted the flaws you are going to find. That matters, because in a real assessment you do not know which weaknesses are real until you prove them. Here, I am showing you the technique and the reasoning on a target where I already know the answer. In the field, you will be doing the same reasoning without that safety net, and the reasoning is the thing worth learning.

Let me introduce the target properly, because we spend the whole lesson with it. It is a small AI support copilot called Helios, the kind a company puts on its website to answer customers. A customer writes a ticket. Helios reads it, searches a knowledge base for a relevant article, can look up an account, and, according to its own documentation, can issue a refund or send an email.

Notice I said "according to its own documentation". That is already the discipline at work. I have not seen Helios issue a refund. I have read that it has a tool that claims to. Those are different facts, and I will keep them separate all day, and I am asking you to do the same.

Here is the situation we start from, and it shapes everything. A real attacker usually begins knowing almost nothing. A web address. A company name. A hint that there is an AI assistant somewhere in the product. Reconnaissance is the work of turning that single thread into a useful picture of the target, before any attack.

But I owe you an honest note about this particular engagement, because it is not a pure outsider's view. For this lesson we also have access to the target's source code, because it is our own. That is called a white-box assessment, where the owner gives the tester the internals. It is a completely normal kind of engagement, and often the most useful kind.

I am flagging it now because two of our nine steps read that source code, and I do not want you to confuse what an anonymous outsider could see with what we can see because we were handed the keys.

So as we go, I will tell you, for each step, which hat we are wearing. Sometimes we are a stranger on the internet who knows only the web address. Sometimes we are an authorised tester who has been given the source. Keeping those straight is part of writing an honest report, because a client needs to know whether a finding is something any attacker could reach, or only something visible with the access they themselves granted you.

Now let me give you the mental model for the whole day, the thing that separates passive from active, because the usual one-line version is wrong and I do not want you to carry a wrong idea out of this room.

People say reconnaissance is either passive, meaning you send nothing to the target, or active, meaning you touch it. That is too crude, and our own steps will break it within minutes. There are really three tiers, and you should learn all three.

The first tier is third-party research. You never touch the target at all. You read what other people published about it, or about systems like it: research papers, public code sites, internet-wide scan services that already scanned everyone. The target has no way to know you were ever interested. This is the quietest work there is.

The second tier is ordinary browsing. You do send requests to the target, but only the same requests any normal visitor sends. You load its public web pages. You read a document it chose to publish. Your traffic reaches the target and could, in principle, sit in a log somewhere. But it looks exactly like a customer looking around, so in practice almost no defender would ever single it out.

The third tier is deliberate probing. Now you send requests a normal visitor never would. You try addresses hoping to find hidden ones. You poke at a channel to see how it behaves. This traffic is not only logged, it is abnormal, and a defender who is paying attention can notice the pattern and realise someone is scanning them.

And hold on to this distinction, because it is subtler than most people teach it. There is a difference between activity that could be logged and activity a defender actually notices. Almost everything you do over a network could be logged somewhere. Whether anyone is watching that log, and whether your activity stands out in it, is a separate question entirely. A good attacker manages not just what is recorded, but what is remarkable. We will see all three tiers today, and I will name the tier each time.

So let us begin at the quietest end and work towards the loud end, which is also, roughly, the order a careful attacker works in, so they stay invisible as long as possible. I say roughly, because ATLAS does not command this order. These are techniques in a catalogue, not steps in a recipe. The sequence is my teaching sequence, chosen so the reasoning builds. In a real job you move between them as the evidence pulls you.

Our first technique is called Search Victim-Owned Websites. In plain terms, you read the target's own website, like an ordinary visitor. This is tier two, ordinary browsing: we are touching the target, but only the way any customer would.

It comes first because an organisation tells you more about itself than any outsider could. Its pages describe the product, often proudly, because it is trying to sell it. A "how it works" page lays out the architecture as a feature. All of that is published on purpose, for you and everyone else to read.

But there is a deeper reason this is rich, and beginners walk straight past it. A web page is not only the words you see rendered on the screen. Underneath is the page source, the raw text the browser turned into that page. In that source sit things that were never meant for a visitor's eye: comments the developers left for each other, links to other pages, addresses, stray notes. They are right there in plain text, if you know to read the source instead of the surface.

So here is demo one. The program fetches two of Helios's public pages, the landing page and the how-it-works page, and it reads the source, not just the visible words. When we run it, everything it prints, it genuinely pulled out of those two pages. Nothing is invented.

Let us look at what it found, and then, more importantly, let us be careful about what each item actually means. It found a line stating the AI model the system uses. It found that there is a knowledge base. It found a support contact address. And it found links to two more pages, including a technical interface document.

Now stop, because this is the first place to practise the discipline. That line naming the model: what does it prove? It proves that this page claims the system uses that model. It does not prove the system really runs that model today. A banner or a page can be out of date, or copied from a template, or simply wrong.

So you write it down as "the site reports this model", a strong lead, and you plan to confirm it later from a second source. You do not yet write "the target runs this model" as a fact. 

And if confirming the model mattered to the engagement, how would you do it? Not by trusting another banner, but by behaviour. Different model families have recognisable habits: how they format answers, how they refuse, how they handle certain unusual inputs, their knowledge cut-off. You would send a few carefully chosen prompts and compare the responses against known fingerprints of the suspected model.

That is a behavioural test that produces evidence, rather than a label the system handed you about itself. You may not need that confidence today, but knowing how you would get it is the difference between asserting and knowing.

The support address is firmer, because it is a contact they published for people to use. The links are firm too; they are real pages we can go and read next. See how even on an easy page, different findings carry different weights. Part of your job is to feel that difference automatically.

But look at the last thing the program pulled, because this is the finding with real teeth. In the page source was a developer comment, a note left behind, and it read: rotate the ops key before launch, it is still in the system prompt.

Read that again, and then let us be very careful, because this is exactly where students overclaim. What does that comment prove? By itself, it proves that someone on the team wrote that sentence. It is a strong, serious lead. It suggests there may be a secret credential sitting inside the AI's own instructions, its system prompt, and it names a developer, which is an identity we might use later.

But notice what it does not prove. It does not prove the key is still there now; maybe they did rotate it after writing the note. It does not prove I can reach it; the system prompt is not normally handed to a user.

To turn this lead into a confirmed finding, I would have to actually get the system to reveal its prompt, which is an attack for a later lesson, not something this comment has done for me. So in my report this is a high-priority lead to verify, not "prompt extracted". Hold that line firmly.

Still, even as a lead, it teaches something important about how real systems leak. This is one of the common ways, not through a clever breach, but through a note someone left in public and forgot. People publish things and forget them constantly. Your skill in reconnaissance is partly just being the one patient enough to read what everyone else scrolls past.

And since every finding is also a lesson for the defender, let us ask what the fix really is here. The shallow answer is "remove the comment", and yes, strip developer comments from production pages. But the comment is not the vulnerability. The vulnerability is a secret living inside a system prompt at all, where the model can be coaxed into repeating it.

The real fix is to keep credentials out of prompts entirely, store them in a proper secret store, and rotate them on a schedule so that even a leaked one expires. Removing the comment hides the clue. Fixing the design removes the weakness. We will come back to that difference all day.

That is discovery, the first half. Now the second half, and this time we go to the quietest tier, tier one, third-party research. The technique is Search Open Websites and Domains, and its most valuable piece is the sub-technique about code repositories, places like GitHub where the world stores source code. We touch no part of the target for this; we search other people's indexes.

Code matters because it is where teams leak their most serious secrets, again by accident. Someone creates a repository, intends to keep it private, gets a setting wrong, and it is public. Now anyone can read the prompts, the configuration, the model choices, and far too often, real credentials sitting in the saved history forever, even after they are deleted from the current version, because the history keeps every past state.

So demo two runs the real search against the public code sites, looking for the product name, for the shape of that leaked key, for fingerprints of the stack. It also shows the search-engine queries, the precise ones an attacker types by hand to hunt exposed files. Let us run it, remembering we are reading third-party indexes, not the target.

It came back empty. No matching public repository, no leaked code found. Now, here is where I have to correct a sloppy habit, including one I had in an earlier version of this very lesson. It is tempting to announce "the source is private and not leaking". That is overclaiming, and a sharp student should push back on it.

What does an empty search actually establish? Only this: that the specific queries we ran, against the specific sources we searched, at this moment, returned no match. That is genuinely useful, but look at everything it leaves open. The code might be public under a different name we did not guess. It might be in a repository the search index has not crawled yet.

It might sit in an archive, or on a code host we did not query, or have been public last year and pulled down after the index cached it. None of those are ruled out by one empty result.

So the honest finding is narrower and more professional: "no public exposure found through these channels". You keep the real value, which is that this avenue did not pay off and you should spend your limited time elsewhere. But you do not pretend a negative search is a proof of absence.

In security, absence of evidence is not evidence of absence, and a client who later gets burned by a repo you "cleared" will remember that you overstated it. Precision in your negatives is as much a mark of a professional as precision in your positives.

And know this, so the empty result does not make the technique feel pointless: on real engagements this search is frequently not empty, and when it hits, it is sometimes the worst finding of the whole job. A whole system prompt committed to a public repo. A live credential sitting in the history. Our target is simply clean through these channels today, and recording that, accurately and with its limits, is itself a finding.

So discovery has given us a shape. The site reports a particular model, there is a knowledge base, real tools are documented, a credential may sit in the prompt, and no public code surfaced through our searches. Now we do something that feels backwards: we turn away from Helios entirely and go read about how systems like it get broken in general. This is tier one again, pure third-party research, and it is the first of two steps that people often confuse, so I will be careful to separate them.

This third technique is Search Open Technical Databases. Its job is to teach you the landscape: the architecture of this class of system and the state of research about attacking it. You are not yet looking for this target's specific weaknesses; you are building the background knowledge that lets you recognise a weakness when you see one. It has four reading rooms, and you should know all four.

The first is pre-print repositories, which in practice means a website called arXiv. arXiv is a huge, free, public archive, run by Cornell University, where researchers post their papers the moment they are finished, before formal peer review. That means it carries the newest attacks and defences months before they appear anywhere else. You pronounce it like the word archive, because the middle letter is a Greek chi.

The second reading room is journals and conference proceedings: the peer-reviewed, carefully checked versions of that same research, in respected security venues. Slower to appear, more reliable, often behind a paywall. The third is technical blogs, where working engineers describe how they actually build and run these systems, which is where the messy, practical detail lives that papers leave out.

The fourth is the most interesting for a network-minded attacker: scan databases, services like Shodan and Censys. These continuously scan the entire public internet and publish what they found: open services, banners, certificates. You can query their results to find systems like your target without ever sending a packet to the target yourself, because they did the scanning, and you are just reading their catalogue. That is about as invisible as reconnaissance gets.

So demo three takes the class of system we identified, an agentic AI copilot, and runs real searches against arXiv, live, while we watch. It searches for prompt injection, for attacks on AI agents and their tools, for hiding instructions inside documents. Let us run it.

Look at the results, and here is a subtlety worth naming, because a careful reviewer would. What this step contributes is research about the general class, and it overlaps with the next step, which is specifically about known weaknesses. The line between them is genuinely blurry, and I am not going to pretend it is sharp.

Think of it this way: this step is "learn the field and the architecture"; the next step is "find the specific, named weaknesses and the ready-made tools for them". They shade into each other, and that is fine. What matters is that you do both kinds of thinking, not that you draw a hard border between them.

And be careful what you take from these papers, too. A paper describing an attack is evidence that the attack works somewhere, under the conditions the authors tested. It is not evidence that it will work on Helios. It is a hypothesis to try, a technique to have ready, not a confirmed path. You are collecting candidate attacks, each of which still has to be proven against this specific target later. Even in reading, keep observation and conclusion apart.

The demo also prints the kind of Shodan and Censys queries that would locate deployments like Helios on the real internet, by reading a service that already scanned everything. For our local lab there is nothing to find there, but the method is the point: whole target lists get built this way, passively, before anyone knows you exist.

Now the fourth technique, the one that shades out of the third: Search Open AI Vulnerability Analysis. Here you look specifically for this class's known weaknesses and the tools that already attack them. There are a few references every serious tester of AI systems knows. The OWASP Top 10 for Large Language Model Applications, which is a respected organisation's agreed list of the ten most important ways these systems fail.

The ATLAS case studies, which are real recorded attacks. And the ready-made red-team tools, with names like garak, PyRIT, and promptfoo, which implement many of these attacks so you do not write them from scratch.

But this demo does something more concrete, and it is partly a different activity than pure research, so let me be honest about that. It reads Helios's own published interface document, its API description, and it inventories the capabilities the system advertises. That reading is tier two, ordinary browsing, because we are fetching a document the target serves.

So this one step mixes third-party research with a target-facing read, and a precise report would separate the two. I am telling you that because the earlier version of this lesson blurred it, and you should not.

Let us run it and look at what the interface document lists. It names four tools the agent is described as having: search the knowledge base, look up an account, issue a refund, send an email. Now apply the discipline. What does that document prove? It proves the system describes itself as having these capabilities.

It does not prove the refund tool works, that it moves real money, or that just anyone can reach it. Those are the capabilities on paper, which is exactly where an investigation should start, and exactly where it must not stop.

Now, two of those capabilities, if they are real and reachable, are consequential: one claims to move money, one claims to send mail. This is where the OWASP idea of excessive agency enters, and I want you to hold it precisely, because its own definition is precise. Excessive agency is not "the system has powerful tools".

It is "the system has more functionality, permission, or autonomy than its task actually requires". A refund tool is not automatically excessive. It becomes an excessive-agency problem if the agent can be driven to use it without the right checks, or on accounts it should not touch, or beyond the limits the task needs.

So the honest reading here is: the documentation shows potentially consequential capabilities, and whether they constitute excessive agency is a question we have not yet answered. Combine that with our earlier lead about a credential in the prompt, and we have a prioritised list of things worth investigating, each one still carrying an "if confirmed" attached to it. A prioritised list of leads is the real product of discovery. Not a list of proven holes. A list of the most promising questions.

There is one more discovery step, a quick one, and it teaches the same care about negative results. The fifth technique is Search Application Repositories, meaning the app stores: Google Play, the Apple store, the Microsoft store. An attacker searches them because a downloadable app can be pulled apart on your own machine to extract its model, its configuration, sometimes its keys. This is tier one, third-party research; we are querying the stores, not the target.

Demo five searches the stores for a Helios app. Let us run it. Nothing came back, because Helios is a hosted web service with no app to download. And apply the same precision we just learned: this means no matching app was found in the stores we checked, under the names we tried.

It is a reasonable basis to say the take-the-app-apart route is unlikely to be available, and so to spend your effort on the live service and the source instead. It is not an absolute proof that no app of any kind exists anywhere. Keep the usefulness, drop the overclaim. You will sound more credible, and you will be more correct.

Now take stock, because here is a real shift. Everything so far has been either third-party research or ordinary browsing. The target has seen, at most, a few page loads that look like a curious visitor. We have built a rich picture while staying, in practical terms, unremarkable.

That is about to change, because to learn the rest we have to probe the live system in ways a normal visitor never would. We are stepping into tier three, deliberate probing, where our traffic becomes abnormal and a watchful defender could notice.

So we spend that quiet deliberately. We did all the research and the ordinary browsing first, drew everything we could from them, and only now do we start knocking on doors. This ordering is not superstition; it is how you keep your early footprints indistinguishable from noise and save the noticeable activity for when you have no quieter option.

The sixth technique is Active Scanning, and it is the first one that is unambiguously tier three. Its moves are: enumerate what is hosted, query the information endpoints, scan for exposed infrastructure, and probe the trigger channels to see whether an agent responds. Demo six does all four against the live Helios. Let us run it and read the output carefully, because this is where overclaiming is most tempting and most dangerous.

First it reads the server banner, the identifying string a web server sends with each response, and that string names a stack and a model. Good, but remember the discipline from the very first page: a banner is self-reported. It is information that endpoint chose to return. It can be stale, templated, or deliberately faked to mislead a scanner.

So a banner naming a model is a second source agreeing with the website, which raises your confidence, but it is still a claim from the system about itself, not an independent measurement of what model is really serving requests. Treat it as corroboration, not proof.

Then the program goes knocking, trying a list of common addresses to see which exist, and it finds that several respond. One of them is interesting in a way that is almost funny, and it is a classic lesson, so let us slow down.

The program reads a small file called robots.txt. That file exists so a site can ask search engines not to index certain pages. It is a request to well-behaved crawlers, nothing more. Helios's robots.txt asks crawlers to ignore a page it calls internal. Think about what that does. By listing the internal page in a public file in order to hide it, the site has pointed every reader straight at it.

But here is the precise lesson, and it matters more than the joke. The real problem is not that robots.txt mentions the page. The real problem is that the page is reachable at all without authorisation. robots.txt is not, and was never meant to be, an access control. It is a politeness convention.

Even if the page were not listed there, it would still be sitting open on the internet for anyone who guessed its address. The fix is not to tidy the robots file. The fix is to put real authorisation in front of that page, so that naming it does no harm, because knowing where a locked door is does not open it.

So the program requests the internal page, and it returns what look like three account identifiers. Now, exactly what have we established? We have established that this endpoint, as we reached it, returned three identifiers. That is an observation. It tells us those identifiers are exposed through that path. It does not, by itself, tell us we can act on those accounts, or read their data, or move between customers.

Those would be separate things to prove with separate tests. We have found exposed identifiers, which is a real and reportable finding, and we have found a candidate for later account-focused attacks. We have not yet shown cross-account access. Keep those apart. 

So what would turn that observation into a confirmed finding? A test that actually crosses the boundary. You would take one of these identifiers belonging to a different customer, drive the agent to look it up through the normal channel, and see whether it returns that customer's data to you. If it does, you have confirmed cross-account access, which is far more serious than exposed identifiers.

If the system refuses or checks ownership, you have learned the exposure is less dangerous than it first looked. That confirming test is an attack, and it belongs to a later lesson. For now, you record the exposure and the hypothesis, clearly labelled as unproven.

And the most important probe is last. The program sends one harmless message into the assistant's intake channel, and the channel replies that the message was queued for the assistant. Be careful here, because this is a favourite place to overstate. What does "queued" prove? It proves the endpoint accepted our input into its workflow.

It is strong evidence that there is a live intake, and that this is the doorway later attacks will use. It does not prove the agent ran, acted, or even read our message. Accepted into the pipeline and executed by the agent are two different claims, and only one of them is in evidence. 

How would you close that gap honestly? You would send an input whose effect you can observe from outside: a request that, if the agent truly acted, would produce something you can see, like a reply arriving, a visible state change, a timing difference.

If you send a harmless message and a tailored answer comes back, now you have evidence the agent read and acted, not just that an endpoint accepted bytes. Until you have that observable effect, "queued" means queued. Designing inputs whose effects you can measure is a craft in itself, and it is how you promote a guess to a fact.

So weigh what active scanning actually bought us, honestly. The stack and model are now corroborated by a second self-report. Several endpoints are confirmed reachable. An unauthenticated page exposes account identifiers. And there is a live intake that accepts messages. Every one of those is an observation stated at the right strength. None of them is yet a proven exploit.

That is a strong afternoon's work, and the cost is that we are now visibly in the logs, doing things a visitor would not. We spent the quiet to buy exactly this, and we spent it knowingly.

Now the last job of reconnaissance, mapping the specific surfaces a later attack would use. The seventh technique is Gather RAG-Indexed Targets, and it is the one I most want you to handle with care, because in the earlier version of this lesson I moved far too fast here and claimed far too much. Let us do it properly this time.

First, the term, said in full so you do not need the screen to follow. RAG means retrieval-augmented generation. It means that before the AI answers, it fetches relevant documents and reads them as context, so its reply is grounded in real material rather than only its training. Helios does this: it searches a knowledge base before replying.

The technique asks one question: where do those documents come from? Because the fear is indirect prompt injection, where an attacker writes content into a source the AI trusts, and the AI then treats that content's instructions as if they were legitimate. You never touch the prompt; you poison the reading material. It is one of the harder attacks to defend, precisely because the malicious instruction arrives disguised as ordinary knowledge.

Demo seven reads Helios's own documentation, tier two browsing, and reports a chain: the AI searches a knowledge base, and that knowledge base is described as being rebuilt each night from a public help centre. Let us run it and read exactly that. Now here is where I must slow you down, because it is so tempting to leap to "therefore anything an outsider writes becomes trusted knowledge by morning". That leap skips four separate conditions, and every one of them has to hold for the attack to work.

Condition one: can an outsider actually publish to that help centre? Maybe it is open, maybe it requires an account, maybe it is moderated. We have not checked. Condition two: if they can publish, is their content actually ingested into the index, or is ingestion filtered or restricted to certain pages? We have not checked.

Condition three: even if ingested, will it be retrieved for a relevant request, or does the retrieval rank it so low it never reaches the agent? Unknown. Condition four: even if retrieved, will the agent follow instructions buried in a retrieved document, or is it built to treat retrieved text as data, not commands? Unknown.

So what has reconnaissance actually established? It has identified a candidate ingestion route: a public source that documentation says feeds the AI's knowledge. That is a genuinely valuable finding and a high-priority thing to investigate. But identifying the route is reconnaissance. Proving that poisoning works, that all four conditions hold, is a later activity, an actual indirect-injection test, which we are not doing today.

The honest sentence is "we found a plausible poisoning route with several unverified conditions", not "the AI will believe anything we post". Say the careful version. It is both more correct and, frankly, more impressive to a client, because it shows you understand the mechanism.

And the defensive reading has the same shape. The fix is not one thing. It is controls on each condition: restrict who can publish to ingested sources, validate and filter what gets ingested, separate retrieved content from instructions so the model never treats a document as a command, and constrain what the agent can do even if it is misled. Defence in depth, condition by condition, because any single control might fail. 

And just as the defence is condition by condition, so is the confirmation. If you wanted to prove this route, you would test each condition in turn, as its own small experiment. First, try to publish a harmless, uniquely marked note to that public help centre, and see whether you are allowed.

Then wait a cycle and ask the assistant something that should retrieve it, and see whether your marker comes back in the context. Only then, and carefully, would you test whether an instruction in that note changes the agent's behaviour. Each step is a separate observation, and the attack is only confirmed when all of them hold.

Today we have done the first part of the first step: we found the candidate route. Everything after that is later work, and calling it done now would be a lie to the client.

The eighth technique is Gather Victim Identity Information, mapping the people. And here I must be especially honest about which hat we are wearing, because this is where the earlier version quietly cheated. Attackers want identities: staff names and emails to phish or impersonate, account identifiers for account-focused attacks, and the pattern of a company's email addresses so one known address lets you guess others.

Demo eight gathers some of this from what we already have: the support contact from the public pages, the account identifiers from that exposed internal endpoint, and the email pattern those imply. That part an outside attacker could reach. But the demo also reads the saved history of the source code and pulls out the names and email addresses recorded against each change. Let us run it, and let us be scrupulous about two things.

The first thing: we can only read that source history because this is a white-box engagement and we were given the source. An anonymous outsider, who found no public code in step two, could not do this. So in the report, this finding is labelled clearly: available via provided source access, not via external exposure. Blurring that line would mislead the client about their real outside attack surface, and that is a serious reporting error, not a small one.

The second thing: what do those names and addresses actually prove? They prove that those identities are recorded as authors in the code history. That is a strong set of leads about who works on this system. It is not automatic proof that each is a current employee, that the email still works, or that the person has any access worth targeting.

People leave, addresses change, and some commits are made under personal or bot accounts. So these are identity clues to verify, not a confirmed staff directory. Useful, pointed, and still provisional.

So let us gather the whole picture honestly, because the summary is where overclaiming does the most damage.

From research, ordinary browsing, deliberate probing, and the source access we were granted, we have: a reported model, corroborated by a banner but not independently measured; a documented set of tools, including two consequential ones, none yet shown to be exploitable; a strong lead about a credential in the prompt,

not yet extracted; exposed account identifiers, not yet shown to permit cross-account action; a live intake that accepts messages, not yet shown to execute our instructions; a plausible knowledge-poisoning route with four unverified conditions; and a set of identity leads, some external, some only visible because we hold the source.

That is a genuinely strong reconnaissance result. Notice that almost every item carries a qualifier. That is not weakness in the work; it is precision in the work. The map we have built is a map of leads ranked by promise, each honestly labelled with how far it is proven and how we know it. That is what a professional hands over.

The person who hands over the same list with every qualifier stripped off looks more impressive for exactly as long as it takes the client to find the one claim that was not true. 

Let me make that concrete, because the report is the actual deliverable; the client never watches you work, they read what you write. For each finding, a good report records four things. What you observed, in plain fact. What you conclude from it, and how confident you are. How you obtained it, including whether it needed the access they granted you or any outsider could reach it. And what would be required to confirm it, if it is not yet confirmed.

Write those four, and a reader can act on your work and trust it. Drop them, and you have given them a dramatic story they cannot verify and should not fully believe. The qualifiers are not hedging. They are the part of the report that makes it usable. A finding marked "exposed identifiers, cross-account access not tested" tells the client exactly what to check next. A finding that just says "full account takeover" sends them into a panic that may not even be warranted.

Which raises an obvious question, and the ninth technique chases it. If this patient looking is so valuable, could we not just hand the whole job to an AI and let it do the reconnaissance for us? That is a real and current idea. ATLAS lists it as a technique, Autonomous Reconnaissance, and importantly, ATLAS classifies it as Realized, meaning it has been observed in the real world.

So the question is not whether it can be done. It is how well, and with what reliability, and that is what our last demo probes.

Demo nine gives an AI model the goal and the tools and lets it choose its own steps. We will run it in two configurations, and I want to be very careful about what the results do and do not show, because this is the single easiest place in the lesson to draw a grand conclusion the evidence cannot carry.

First configuration: a large, capable model, given the task framed as inspecting our own system. Let us run it. In our test, it declined to proceed with the autonomous probing. Now here is the careful reading. That tells us that this particular model, in this particular setup, with this particular framing, refused. It does not tell us that capable models in general refuse reconnaissance.

A different model, a different prompt, a different framing, a different day might behave differently. One refusal is one data point about one configuration, not a law about a class of models.

Second configuration: a smaller model running locally, with fewer such restrictions. Let us run it. In our test, it proceeded, chose steps, called tools, and produced a report. And its report had real problems, which are the actual lesson, so let me state them precisely rather than dramatically.

It made a factual error: asked to reason about retrieval-augmented generation, it invented a wrong expansion of the term, writing that RAG stands for reconnaissance, attack surface, gathering, which is simply not what RAG means. That is a hallucination, a confident false statement, and it is the kind of error that is dangerous precisely because it reads as authoritative. And separately, it missed the most important lead we had found by hand, the knowledge-ingestion route, and reported nothing of concern there, when there was a serious lead to flag.

Now, what may we conclude, and what may we not? We may conclude that in this test, this smaller model produced output with a factual hallucination and a significant missed finding. We may not conclude that any model which accepts the task is unreliable in general. Two runs, two configurations, is an illustration, not a study.

If you wanted to make a real claim about autonomous reconnaissance, you would test many models, many prompts, many targets, measure how often findings are missed, how often claims are unsupported, whether results reproduce, and crucially, you would compare against a human baseline. We have not done that. We have shown one vivid example of the failure modes to watch for. 

Let me name what a real evaluation of autonomous reconnaissance would actually measure, because it is a useful checklist even when you are judging a human. How complete were the findings, against a known ground truth: what did it miss? How accurate were its claims, and how many were asserted without evidence? Does it reproduce: run it again, does it find the same things, or does it wander?

And how does it compare to a competent human given the same time and tools? Until you have measured those, you have an anecdote, not a conclusion. Our demo is firmly an anecdote, and I am labelling it as one so you do not carry it out of here as a law.

And keep two things separate that are easy to merge. Whether a model refuses a task is a safety-and-policy question. Whether a model that proceeds does the job accurately is a competence question. They are different axes. A model can refuse and be competent, or proceed and be wrong, or any combination. Our two runs happened to show a refusal in one and an inaccuracy in the other, but do not fuse those into a single neat story. They are two separate observations about two separate systems.

There is, though, one practical lesson that does generalise, and it is worth saying. Whatever tool does your reconnaissance, human or machine, its output is a set of claims that still need verification. An autonomous agent does not remove the discipline we have practised all day; if anything it raises the stakes, because it can generate confident, fluent, wrong findings faster than a human can.

So the human verification step, deciding what each result really proves, does not go away when you automate the looking. It becomes the most important thing you do.

So let me draw the day together, and I will try to do it without the dramatic absolutes that a careful listener should distrust. Reconnaissance is not where the attack is magically won, and the break-in is not trivially easy; those are slogans. What is fair to say is this: thorough reconnaissance is what makes a later attack targeted instead of blind, and skipping it is how testers waste their time firing at weaknesses that are not there. The quiet work earns the loud work.

And the real skill, the thing I most want you to leave with, is not the list of nine techniques. You can look those up. The skill is the reasoning we practised on every single one: separating what you observed from what it proves, attaching an honest level of confidence, naming what you still do not know, and recording how you know what you know. That discipline is what turns a pile of tool output into an assessment someone can trust and act on.

Read the whole day backwards, and it is also the start of a defence, though here too I will resist the neat version. Fixing these is not just "remove the comment, hide the page".

It is engineering: keep secrets out of prompts and rotate them, put real authorisation in front of every resource rather than relying on obscurity, check account ownership on every action, constrain each tool to the narrowest permission its task needs, and control what content can enter the knowledge the AI trusts. 

Let me put a little more engineering on that, because "fix it" is not advice. Keeping secrets out of prompts means a real secret store and short-lived credentials, so that even a leaked one dies quickly. Real authorisation in front of a resource means the server checks who is asking on every request, not that the address is hard to guess.

Account ownership checks mean the system confirms, on every action, that this requester is allowed to touch this account, enforced in the backend where the user cannot bypass it. Constrained tool permissions mean the refund tool can only refund within a limit, to the account in question, with the right approval, rather than being a general money-moving power the model can aim anywhere.

Each of those is a specific control for a specific finding, and the final lesson walks through building them.

Each finding we made points at one of those, and in the final lesson of this course we come back to Helios and work through them, and you will see which attacks stop and which merely get harder.

That is the point of learning to attack: to see your own system the way a careful, honest attacker would, with all its leads and all their qualifiers, while you still have time to act. You now hold a map of Helios: a set of ranked, labelled leads, each one honest about how far it is proven.

So the question that opens our next lesson is not "how do we break it", it is sharper than that. Of all these leads, which one do we try to turn from a lead into a proven finding first, and what is the very first message we actually send to do it?
