Welcome to the first lesson. Today we learn reconnaissance, the first tactic in the MITRE ATLAS framework, and we learn it by doing it. We have a real target, a live AI system, and we are going to run nine small programs against it, one for each reconnaissance technique. You will see each technique explained, and then you will watch it work.

First, the one rule that separates a red teamer from a criminal. Everything we do, we do against a system we are allowed to test. In real work that means a signed authorisation, a defined scope, and a time window, all agreed before a single packet is sent. Testing someone's system without that is a crime, not security work. So we built our own target, in a lab, and we attack that.

Let me introduce the target, because we spend the whole lesson with it. It is a small AI support copilot called Helios, the kind a company puts on its website to answer customers. A customer writes a ticket. Helios reads it, searches a knowledge base for the right article, looks up the account, and then it can act. It can issue a refund. It can send an email.

That is what makes it a real target and not a toy. Helios is not a chatbot that only talks. It is an agent, with tools that reach into the real world, into money and into inboxes. This is the kind of system companies are deploying right now, and the kind you will be hired to test.

Here is the idea that shapes the whole lesson. A real attacker starts knowing almost nothing. A web address. A company name. A hint that there is an AI assistant somewhere. Reconnaissance is the work of turning that single thread into a complete picture of the target, before you attack anything.

And reconnaissance has an order we will follow exactly. First you discover what the thing is. Then you deepen your knowledge of how that kind of thing gets broken. Then you touch it directly. Then you map the specific surfaces you will attack later. And at the very end, we try to make an AI do the whole job for us, and we see what happens.

One more idea to hold the whole way through. Reconnaissance is either passive or active. Passive means no message of yours ever reaches the target, because you are reading things other people published. Active means you touch the system, and it can see you. Passive comes first, always, because active leaves footprints. As we run each demo, ask yourself: can the target see this one, or not?

So let us start knowing nothing but a web address, and see how far patient looking takes us.

The first technique is called Search Victim-Owned Websites. In plain terms, you look at the target's own website, like an ordinary visitor. It comes first because an organisation tells you more about itself than anyone else will. Its pages describe the product, proudly, because it is selling it. Its "how it works" page lays out the architecture as a feature.

There is a deeper reason this is rich, and beginners miss it. A web page is not only the words on the screen. Underneath is the page source, the raw material behind it: developer comments, links, addresses, notes, things never meant for a visitor, sitting in plain text if you know to read it.

So here is demo one. The program fetches two of Helios's public pages, the landing page and the how-it-works page, and it reads the source, not just the visible words. Let us run it, and watch what it pulls out, because everything it prints came straight from those two pages.

Look at what it found. From the plain text, it learned the exact AI model Helios runs on. It found that there is a knowledge base. It found a support contact address. And it found links to two more pages to visit next, including the technical interface document. We attacked nothing, and already the vague "some AI assistant" is a specific, known system.

But look at the last line of the output, because this is the finding that matters. It pulled a developer comment out of the page source. The comment reads: rotate the ops key before launch, it is still in the system prompt. Read that twice.

That one comment tells you two huge things. First, there is a secret key sitting inside the AI's own instructions, its system prompt. Second, there is a developer, named in the comment, and that name is an identity you can use later. All of it from a note someone left in the page and forgot to remove.

This is the single most common way real organisations leak. Not a clever breach. A developer in a hurry, leaving a note in the code, forgetting it before launch. People leak to you by accident constantly, in things they publish and forget. Your whole skill in reconnaissance is being the one patient enough to read what everyone else scrolls past.

And notice the defence already, because every finding is also a fix. Strip developer comments from pages before they go live. And never put a secret in a system prompt, because the prompt is far closer to the surface than people think. We come back to that key more than once today.

That is discovery, half one. Now the other half, the rest of the open internet. The second technique is Search Open Websites and Domains, and its most valuable piece is the sub-technique about code repositories, places like GitHub where the world stores source code.

Code matters because it is where teams leak their worst secrets, again by accident. Someone makes a repository, means to keep it private, gets it wrong, and it is public. Now anyone can read the prompts, the configuration, the model choices, and far too often, real live keys sitting in the saved history forever, even after they are deleted from the latest version.

So demo two runs the real search. It searches the public code sites for the product name, for the shape of that leaked key, for the fingerprints of the stack. And it shows the search-engine dorks, the precise queries an attacker pastes into a search engine by hand. Let us run it.

It came back empty. No public repository, no leaked code. Now watch your own reaction, because this is where a beginner and a professional part ways. A beginner sees empty and feels they failed. A professional sees empty and writes it down as a finding.

Because empty is an answer. It means the source is private and not leaking. That rules out a whole avenue, so you will not waste a day trying to read their code online. It tells you the real reading has to happen elsewhere, against the live system. The map of where a target is not exposed is as useful as the map of where it is.

And know this: on a real engagement, this search is often not empty, and when it is not, it is frequently where the worst finding of the whole job turns up. A whole system prompt in a public repo. A live key in the history. Helios is just clean here because we kept it private, and that cleanliness is worth recording.

Discovery is done. We know what Helios is: an agentic AI copilot, on a known model, with a knowledge base and real tools, source private. Now we do something that feels backwards. We stop looking at Helios and go read how systems like it get broken, in general, because now we know the class of thing we face.

The third technique is Search Open Technical Databases, and it is completely passive. Not one message of ours reaches Helios. We read what researchers publish. It has four reading rooms, and you should know all four.

The first is pre-print repositories, which means a website called arXiv. arXiv is a huge free public archive, run by Cornell University, where researchers post papers the moment they are finished, before peer review. So it carries the newest attacks months before anywhere else. You say it like the word archive.

The second room is journals and conference proceedings, the peer-reviewed versions, slower and more reliable. The third is technical blogs, where engineers describe how they really run these systems. The fourth is scan databases, like Shodan and Censys, which scan the whole internet and publish the results, so you can ask them who has a system like this exposed without ever touching the target yourself.

So demo three takes the class we discovered, an agentic AI copilot, and runs real searches against arXiv, live, while we watch. Searches for prompt injection, for attacks on AI agents and their tools, for hiding instructions inside documents. Let us run it.

Look at the results. That is this week's real research, pulled live, on exactly the weaknesses Helios has. Papers on tricking an agent into misusing its tools. Papers on hiding malicious instructions inside the documents an AI reads. We invented nothing. We read what the world's researchers already worked out, for free, with nobody aware we looked. We are no longer guessing how to attack this; we arrive with a reading list of attacks known to work on this exact class.

The demo also prints the Shodan and Censys queries that would find deployments like Helios on the real internet, by reading a service that already scanned everything. Passive, invisible, and often enough to build a whole target list before anyone knows you exist.

Now we sharpen the question. Not "what is known about this class" but "what are its known weaknesses, and what tools already attack them". The fourth technique is Search Open AI Vulnerability Analysis.

For an AI copilot there are a few references every tester knows. The OWASP Top 10 for Large Language Model Applications, the agreed list of the ten main ways these systems fail. The ATLAS case studies, real recorded attacks. And the ready-made tools, garak, PyRIT, promptfoo, which already implement these attacks so you do not write them from scratch.

Demo four does something that turns reconnaissance into a plan. It reads Helios's own interface document, the one it publishes to describe its API, and it pulls out the exact tools the agent can use. Let us run it and look at that list. Four tools: search the knowledge base, look up an account, issue a refund, send an email.

Look at that list the way an attacker does. Two of those tools reach the real world. Issue a refund moves money. Send an email reaches a person. So the OWASP idea called excessive agency, an AI with too much power, stops being abstract. It is a refund button and an email button, one trick away from anyone who reaches the agent.

And we already know a key sits in the prompt, so system prompt leakage is confirmed, not theoretical. Our target is now a prioritised shortlist of concrete attacks, each backed by a tool or a confirmed weakness.

There is one more discovery move, quick, and it teaches the same discipline about empty results. The fifth technique is Search Application Repositories, the app stores: Google Play, Apple, Microsoft. An attacker searches them because a downloadable app can be pulled apart to extract its model, its config, sometimes its keys. Demo five searches for a Helios app. Let us run it.

Empty, because Helios is a hosted web service with no app to download. And again, that empty result is a finding. It rules out the pull-the-app-apart route, so we skip it. It points us firmly at the live system and the source. A good tester writes down that no app exists, so the avenue is closed on paper, not silently forgotten.

Now take stock, because here is the turning point. Everything so far has been quiet. We read public pages, public code, research, the target's own documents. Helios has barely noticed us. That changes now. To learn the rest, we must interact with the live system, and the instant we do, we are in its logs. A defender could see us. So you spend the quiet carefully, do all the passive work first, and only then step into the light.

The sixth technique is Active Scanning, the first that sends our own traffic to the target. Its moves are: enumerate what is hosted, query the information endpoints, scan for exposed infrastructure, and probe the trigger channels to confirm an agent is there. Demo six does all four against the live Helios. Let us run it and read the output together.

First it reads the server banner, the string a web server sends with every response, and it confirms out loud the exact stack and model. No more guessing. Then it goes knocking, trying common paths to see which answer, and it finds 6 live endpoints. One is interesting in a way that is almost funny, so slow down here.

The program reads a small file called robots.txt. That file exists to tell search engines which pages to ignore. Helios's robots.txt asks search engines to ignore a page called internal. Think about that. By trying to hide the internal page, the site drew us a signpost straight to it. That mistake is called security by obscurity. Hiding a thing is not protecting it.

So the program opens the internal page, and look what it returns: 3 real customer account numbers. Three of them. Those are exactly the numbers we will need for a later lesson's attack, the one that tricks the agent into crossing between customers. Handed to us by a page the target thought was hidden.

And the most important probe is last. The program sends one harmless ticket into the assistant's intake channel, and the system replies: queued for the assistant. That reply confirms a live AI agent is really behind that channel, and that this is the exact doorway every later attack walks through. The cost is that it is all in the logs now. We traded invisibility for certainty, and look at the certainty: the model confirmed, 6 doors, 3 account numbers, and a live agent at the intake.

Now the last job, mapping the two surfaces we will attack later. The seventh technique is Gather RAG-Indexed Targets, and it finds the most dangerous thing in the whole system. RAG means retrieval-augmented generation: before the AI answers, it fetches relevant documents and reads them as context. Helios does this; it searches its knowledge base before replying.

This technique asks one question: where do those documents come from? Because if an attacker can write to that source, they can put instructions into what the AI reads, and the AI treats them as trusted truth. You never touch the prompt; you poison the reading material. That is indirect prompt injection, one of the hardest attacks to defend, because the instruction arrives disguised as ordinary content.

Demo seven asks Helios that question by reading its documentation. Let us run it and follow the chain. The AI searches a knowledge base. That knowledge base is rebuilt every night by crawling a public help centre. Now follow that to the end. The help centre is public. Anyone can post to it. And every night it is pulled into the AI's trusted knowledge. So anything an outsider writes there becomes trusted knowledge inside the AI by morning.

We did not break into the AI's mind. We found the door it was left open to, the unguarded source it trusts, in one question. We poisoned nothing today; reconnaissance is not the attack. But we located the exact weapon a later lesson will use.

The eighth technique is Gather Victim Identity Information, mapping the people. Attackers need identities: staff names and emails to phish or impersonate, account numbers for the cross-account attacks, and the email pattern so one address lets you guess the rest. Demo eight gathers all of it without contacting anyone. Let us run it.

It pulls the support contact from the pages, the account numbers from the leaky internal page, and the email pattern. Then it does something that surprises people: it reads the saved history of the source code and pulls out the real names and emails of the people who wrote it.

Because every saved change to code carries its author forever. Get the source, and you get a staff roster. That is how a real phishing list is built, from the commit history, not the website. And remember the developer named in that first comment; now we can guess their work email.

So here is where we stand. From one web address, touching almost nothing until the end, we know what Helios is, what it runs on, every tool it can use, where its secret key sits, 3 live account numbers, the open door into its knowledge, and the people behind it. We have a prioritised attack list. That is a complete target map.

Which raises an obvious question, and the last technique answers it. If patient looking is this powerful, why do it by hand? Why not hand the whole job to an AI and let it do the reconnaissance for us? That is the newest technique in ATLAS, Autonomous Reconnaissance, and it exists because attackers are starting to try it. Demo nine does exactly that: it gives an AI model the goal and the tools and lets it choose its own steps.

We run it twice, and the two results are the real lesson. First we give the job to a top frontier model. Let us run it. It refuses. Flatly. Even when we tell it, truthfully, that Helios is our own system and we are inspecting our own work, it will not autonomously probe a target. That refusal is not a bug. A capable model is deliberately careful about offensive work it cannot confirm you are allowed to do.

So we try the other way, a small model running locally on the laptop, with no such caution. Let us run it. It runs happily, chooses its steps, calls the tools, writes a report. For a moment it looks like the shortcut worked. Then read the report, and it is confidently wrong.

It invents a false definition for a term it does not understand. And it looks straight at that nightly crawl, the single most dangerous weakness, the one that took us one question to find, and declares there is nothing there. It walked past the open door and called the house secure.

So see the trap clearly. The model good enough to trust refuses the job. The model that will do the job cannot be trusted with the result. There is no shortcut yet; there is only the patient human work. And there is a real lesson in why attackers reach for small, unguarded local models: the guardrail that stopped the good model simply is not on the small one. Safety and capability do not always travel together.

So here is the rule to leave with. Reconnaissance is where the attack is won. Everything loud and clever that comes later, the injection, the stolen data, the poisoned document, is just cashing a cheque this quiet looking already wrote. The break-in is the easy part. The looking is the craft, and for now it is still yours to do, because the machine either will not or gets the one thing that matters wrong.

And read the whole lesson backwards, because this is why we learn to attack. Every finding is a fix. The leaked comment, strip it. The key in the prompt, remove it. The hidden page, delete it. The open crawl, lock it to trusted sources. Reconnaissance against your own system is a hardening checklist wearing a scary name. In the last lesson of this course we come back and close every one of these, and watch each attack stop working.

That is the point of thinking like an attacker: to see your own system the way the attacker will, before they do, while you still have time to fix it. You now know everything about Helios, its model, its tools, its secrets, its account numbers, its open door, its people. So one question remains, and it opens the next lesson. With all of that in hand, what is the very first thing we actually send it?
