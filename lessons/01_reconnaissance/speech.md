I want to start with a confession about how I used to think, because you may be carrying the same idea into this room right now.

When I first started breaking into AI systems, I believed the whole craft was the attack itself. The clever jailbreak. The prompt that slips past the guardrail. The one message that makes the assistant do the thing it was built never to do. That was the glamorous part, the part you see in talks and demos, and I wanted to live there.

So everything that came before the attack, I treated as a chore. The looking. The reading. The slow, unglamorous work of learning about a target before you ever touch it. I thought of it as homework you rush through on the way to the real thing.

I was wrong about that, and I was wrong in a way that cost me. Over the next ninety minutes I am going to show you exactly how I found out, by walking you through a real attack I ran against a real system, one quiet step at a time.

And I am not just going to tell you about it. We are going to run it together. Nine small programs, each one a real reconnaissance move against a real live target, and you will watch each one find something true. By the end you will not just know the name of each move. You will have seen it happen with your own eyes.

Before we touch anything, one word about the rules, because this is the line that separates a red teamer from a criminal. Everything we do in this lesson, we do against a system we are allowed to test. In real work that means a signed authorisation, a defined scope, and a time window, agreed before a single packet is sent. Testing someone's system without that is not security work. It is a crime. So we build our own target, in a lab, and we attack that.

Let me introduce that target, because we are going to spend the whole lesson with it.

I built a small AI support copilot, the kind a real company puts on its website to answer customer questions. I called it Helios. A customer writes in with a problem. Helios reads the ticket, searches a knowledge base for the right help article, looks up the customer's account, and then it can actually do things. It can issue a refund. It can send an email.

That last part is what makes it dangerous, and what makes it realistic. Helios is not a chatbot that only talks. It is an agent. It has tools, and its tools reach into the real world, into money and into people's inboxes. This is exactly the kind of system companies are rushing to deploy right now, and exactly the kind you will be hired to test.

I built Helios so I could attack it safely, in a lab, where breaking it harms no one. And then, the very first time, I did the thing I am warning you against. I skipped the looking. I went straight for a clever attack. And it did nothing, because I was aiming at weaknesses it did not have and tools I had not yet found.

I had been loud, and I had been blind, and I had learned nothing except that I was not as clever as I thought. So I stopped, and I made myself start again properly. From the beginning. From nothing but a web address, the way a real attacker almost always begins.

That is the first idea I want you to hold on to, before we touch a single tool. A real attacker starts knowing almost nothing. A company name. A web address. Maybe just a hint that there is an AI assistant somewhere in there. They do not start with a map. They start with a single thread to pull.

This framework we are learning, MITRE ATLAS, agrees with that. ATLAS is the standard catalogue of the ways AI systems get attacked, assembled from real incidents. And its very first tactic, before any attack at all, is Reconnaissance. The patient business of turning that single thread into a complete picture of the target.

There is a natural order to reconnaissance, and we are going to follow the exact order an attacker follows. First you discover what the thing even is. Then you deepen your understanding of how that kind of thing gets broken. Then, and only then, you touch it directly. Then you map the specific surfaces you will attack later. And right at the end, we try to hand the whole job to an AI and let it do the reconnaissance for us, and we watch what happens.

One more idea before we begin, and it is a line to keep in your head the whole way. Reconnaissance splits into two kinds. Passive, where no message of yours ever reaches the target, because you are reading things other people published. And active, where you touch the system directly, and the target can see you doing it.

Passive always comes first, because active leaves footprints, and you do not want to be loud until you have wrung everything you can from the silence. Hold that tension. Every move we make, ask yourself: is the target able to see this one, or not?

So let us begin knowing nothing. A single web address, and nothing else. Let us see how far patient looking alone can take us.

The first move surprised me the first time, because it is so ordinary it barely feels like hacking. You do not attack. You do not scan. You open the thing and you read it. You look at the target's own website, exactly like an ordinary visitor.

In the ATLAS catalogue this is called Search Victim-Owned Websites. And the reason it comes first is simple. An organisation tells you more about itself than any outsider ever could. Its own pages describe the product in detail, because it is proud of it and it is selling it. Its "how it works" page lays out the architecture, happily, as a feature.

But there is a second, quieter reason this move is so rich, and it is the one beginners miss. A web page is not only the words you see on the screen. Underneath, in what we call the page source, is the raw material the browser turned into that page. Comments the developers left for each other. Links to other pages. Addresses. Notes. Things never meant for a visitor's eyes, sitting there in plain text, if you know to look.

So this is the first thing we will run. The program fetches two of Helios's public pages, the landing page and the little page that explains how the assistant works, and it reads the source, not just the visible words. Watch the output when we run it, because everything it prints, it genuinely pulled from those two pages.

Here is what it found, and I had attacked nothing to get it. In plain readable text, Helios told me which AI model it was built on. It told me it had a knowledge base, a store of documents it searches. It gave me a support contact address. And it gave me links to two more pages to look at next, including its own technical interface document.

All of that, just from reading its public front door. The vague "some AI assistant" was already becoming a specific, known kind of system. But that was not the finding that made me sit up.

The finding that made me sit up was a comment. A note a developer had left in the page source, talking to themselves, that read: rotate the ops key before launch, it is still in the system prompt.

I want you to sit with that sentence the way I had to. A member of that team had, by accident, told me two enormous things. First, that there is a secret key, a credential, sitting inside the AI's own instructions, its system prompt. And second, there is a person, a developer, whose note this is, and that name is an identity I can use later.

And here is the part that unsettled my old belief. I had done nothing an attacker would call an attack. I had opened a web page, the same page any customer opens, and I was already holding the team's worst secret. The looking was not the boring part. The looking was already the damage.

This is the single most common way real organisations leak, and I need you to believe me about how common it is. Not a sophisticated breach. A developer in a hurry, leaving a note in the code, and forgetting to take it out before launch. People leak to you by accident, constantly, in the things they publish and forget about.

Your whole job in reconnaissance is simply to be the person patient enough to read carefully what everyone else scrolls past. That is it. That is the superpower. Attention.

And notice the defensive lesson already sitting here, because every finding we make is also a thing a defender could have prevented. Strip developer comments out of pages before they go live. And never, ever put a secret inside a system prompt, because the prompt is far closer to the surface than people think. We will come back to that key more than once today.

So that is discovery, part one. I had read the victim's own site. Now for the other half of discovery, the rest of the open internet.

The next thing we do is search the wider web and, most importantly, the public code repositories, for anything about Helios. In ATLAS this is Search Open Websites and Domains, and its most valuable piece is the sub-technique about code repositories. Places like GitHub, where the world stores its source code.

Why does code matter so much? Because this is where teams leak their most catastrophic secrets, and again, by accident. Someone creates a repository to store the project. They mean to make it private. They forget, or they get it wrong, and it is public. And now the whole world can read their prompts, their configuration, their model choices, and horrifyingly often, real live keys, sitting in the saved history forever, even after someone deletes them from the latest version.

So the second program runs the real search. It searches the public code sites for the product name, for the shape of that leaked key, for the fingerprints of the stack. And it lines up what we call search-engine dorks, precise search queries that hunt for exposed files and pages that were never meant to be found. These are the exact queries an attacker pastes into a search engine by hand.

And against Helios, this came back empty. No public repository. No leaked code. Nothing. Now watch your own reaction when we run it, because this is a moment that separates a beginner from a professional.

A beginner sees empty and feels like they failed, like they did something wrong, and they move on quietly disappointed. A professional sees empty and writes it down, carefully, as a real finding.

Because empty is an answer. It told me their source code is private and not leaking. That rules out an entire avenue of attack, so I will not waste a day of the engagement trying to read their code off the internet. And it tells me where the real reading has to happen instead. The map of where a target is not exposed is just as valuable as the map of where it is.

And I promise you, on a real engagement, this search is often not empty. When it is not empty, this is frequently where the worst single finding of the whole job turns up. An entire system prompt committed to a public repo. A production key sitting in the history. People do this all the time. Helios is simply clean here, because I kept it private, and that cleanliness is itself worth recording.

So that is discovery done. From two quiet moves, reading public pages and searching public code, we know what Helios is. An agentic AI support copilot, on a known model, with a knowledge base and real tools, and its source is private. We began with a thread, and we have the shape of the thing.

Now we do something that feels counterintuitive. We stop looking at Helios. We turn away from the specific target entirely, and we go and read about how systems like Helios get broken, in general. Because now that we know the class of thing we face, we can collect every attack the world has already invented for that class.

This is the technique ATLAS calls Search Open Technical Databases, and it is completely passive. Not one message of ours reaches Helios during this. We are reading what researchers have published.

And it has four reading rooms, four sub-techniques, and I want you to know all four. The first is pre-print repositories, which in practice means a website called arXiv. Let me explain arXiv, because it matters. It is a huge, free, public archive, run by Cornell University, where researchers post their papers the moment they are finished, before any formal peer review.

Which means arXiv carries the newest attacks and defences months before they appear anywhere else. If you want to know the true state of the art in attacking AI, this is where it lands first. You say it like the word archive, because the X is really a Greek letter.

The second reading room is journals and conference proceedings. The peer-reviewed, carefully-checked versions of that same work, in respected venues. Slower, more reliable, often behind a paywall. The third is technical blogs, where engineers write about how they actually build and run these systems, which is where the messy real-world detail lives.

And the fourth is the most interesting for a network attacker. Scan databases, services like Shodan and Censys, which continuously scan the entire internet and publish what they find. You can ask them who has a system like this exposed, and they answer, and you never touched the target, because they did the scanning, not you. That is pure, invisible reconnaissance.

So the third program takes the class of system we discovered, an agentic AI copilot, and runs real searches against arXiv, live, over the internet, while we watch. Searches for prompt injection against language models. For attacks on AI agents and their tools. For hiding instructions inside documents.

And within seconds, arXiv hands back that very week's real research papers on exactly the weaknesses Helios has. Papers on tricking an agent into misusing its tools. Papers on hiding malicious instructions inside the documents an AI reads, so the AI obeys them. We have invented nothing. We have read what the world's researchers already worked out, for free, with nobody aware we were looking.

Do you see the shift? We are no longer guessing how to attack this thing. We are arriving with a reading list of attacks known to work against this exact class of system, written by people who tested them. That is an enormous head start, and it cost nothing but the patience to read.

The program also shows the Shodan and Censys queries that would find deployments like Helios out on the real internet, by reading a service that already scanned everything, without ever sending a packet to any target. Passive, invisible, and often enough to build a whole target list before anyone knows you exist.

Now we sharpen the question. The last move asked, in general, what is known about this class of system. The next one asks something pointier. What are this class's known weaknesses, specifically, and what ready-made tools already attack them?

ATLAS calls this Search Open AI Vulnerability Analysis. For an AI copilot, there are a few references every serious tester knows by heart. The first is the OWASP Top 10 for Large Language Model Applications. OWASP is a respected security organisation, and this is their agreed list of the ten most important ways these AI systems fail. Prompt injection. Sensitive information disclosure. Excessive agency. It is the industry's shared vocabulary for AI weakness.

The second reference is the ATLAS case studies themselves, real recorded attacks on real AI systems, so you learn from what has actually happened. And the third, the practical one, is the existence of ready-made red-team tools. Tools with names like garak, PyRIT, and promptfoo, which already implement these attacks so that you do not have to write them from scratch. A huge amount of the work is already done, sitting in open-source tools, waiting.

And here the fourth program does something I want you to really understand, because it is the moment reconnaissance turns into a battle plan. It reads Helios's own technical interface document, the one it publishes to describe its own API. And that document hands over the exact list of tools the AI agent is allowed to use. Four of them. Search the knowledge base. Look up an account. Issue a refund. Send an email.

Stop and look at that list the way an attacker looks at it. Two of those tools reach into the real world. Issue a refund moves money. Send an email reaches a human being's inbox. So the scary, abstract idea from the OWASP list, the one called excessive agency, an AI given too much power, suddenly stopped being abstract. It was a refund button and an email button, sitting one successful trick away from anyone who could reach the agent.

And remember, we already know from that developer comment that a secret key lives inside this agent's prompt. So another OWASP item, system prompt leakage, is not a theory either. It is a confirmed, specific, already-located weakness. Our vague target has become a prioritised shortlist of concrete attacks, each one backed either by a tool that already exists or a weakness we have seen with our own eyes.

There is one more discovery move, a quick one, and it teaches that same discipline about negative results. ATLAS calls it Search Application Repositories, and it means the app stores. Google Play, the Apple store, the Microsoft store. An attacker searches them because a shipped, downloadable app can be pulled apart on your own machine to extract its AI model, its configuration, sometimes its keys.

The fifth program searches for a Helios app. There is none, because Helios is a hosted web service, not a downloadable app. Empty, again. And again, that empty result is a genuine finding. It rules out the whole take-the-app-apart route, so we will not spend an hour on it. It points us firmly at the live system and the source as the only real targets. A good tester writes down that no app exists, so the avenue is closed on paper, not silently forgotten.

So let us take stock, because we are at a turning point in the whole lesson. Everything so far has been quiet. We read public pages. We searched public code. We read research. We read the target's own documents. Through all of it, Helios has barely registered our existence. We have built a rich picture of it, and we have stayed in the shadows.

That is about to change, and I want you to feel the weight of the change. To learn the rest, we have to interact with the live system directly. And the instant you do that, the instant your traffic touches the target, you are in its logs. You are visible. A defender watching could see you.

So you spend that quiet carefully. You do all your passive work first, you wring it dry, and only then do you step into the light. This is the discipline that most separates a patient professional from an impatient amateur who gets caught on the first day.

This is Active Scanning in the ATLAS catalogue, the first technique that sends your own traffic to the victim. It has its own set of moves. Enumerate what is hosted there. Query the information endpoints. Scan for exposed infrastructure. And probe the trigger channels to confirm an agent is really there.

So the sixth program touches Helios directly, for the first time. First it reads the server banner, the little identifying string a web server sends back with every response. And it confirms, out loud, what we had only inferred before. The exact stack and the exact model. No more guessing.

Then it goes knocking. It tries a list of likely web addresses, common paths, to see which ones exist and answer. And it finds six live endpoints. Doors that opened. One of them is interesting in a way that is almost funny, and it is a classic lesson, so let me slow right down on it.

The program reads a small file called robots.txt. Now, robots.txt is a file websites use to tell search engines which pages to ignore, please do not index these. It is a polite request, nothing more. And Helios's robots.txt politely asked search engines to ignore a page called internal.

Think about what that means. In trying to hide that internal page, the site had just written a signpost pointing straight at it. The thing meant to conceal it revealed it. This is called security by obscurity, and it is one of the oldest mistakes in the book. Hiding something is not the same as protecting it.

So of course the program opens the internal page. And it hands over three real customer account numbers.

Three of them. Let that land. Real account identifiers, the kind we will absolutely need for the attacks in a later lesson, the ones that trick the agent into crossing from one customer to another. Handed over freely, by a page the target genuinely believed was hidden. This is what active scanning buys you, and it is why, despite the noise, you eventually have to do it.

And then the most important probe of the whole scan. The program sends a single, harmless ticket into the assistant's intake channel. Just a benign message, nothing malicious. And the system replies: queued for the assistant.

That one small reply confirms the thing we most need to confirm. There is a live AI agent really sitting behind that channel, really listening, and this is the exact doorway that every attack in every later lesson is going to walk through. We have found the front door to the mind we are going to attack.

That is the cost and the reward of active scanning, side by side. It is all in their logs now. We traded invisibility for certainty. But what certainty. The stack, the model confirmed, six live doors, three real account numbers, and a confirmed live agent waiting at the intake. You spend the quiet to buy exactly this.

Now we move to the last job of reconnaissance, mapping the two specific surfaces we will attack in the lessons to come. The first surface is the most dangerous thing we find all day, and I want to build it up carefully so you feel why.

This technique is called Gather RAG-Indexed Targets. RAG is a term you will hear constantly, so let me make sure it is solid for you. RAG means retrieval-augmented generation. It means the AI, before it answers you, goes and fetches relevant documents and reads them as context, so its answer is grounded in real information rather than only its memory. Helios does this. It searches its knowledge base before it replies.

And this technique asks one deceptively simple question about that. Where do those documents come from? Because if an attacker can write to the place those documents come from, then the attacker can slip instructions into what the AI reads, and the AI will treat those instructions as trusted truth.

You never touch the AI's prompt. You poison its reading material instead. That is called indirect prompt injection, and it is one of the hardest attacks in all of AI security to defend against, because the instruction arrives disguised as ordinary content.

So the seventh program asks Helios that one question, by reading its own documentation. And here is the chain it found, follow it with me. The AI searches a knowledge base. That knowledge base is not fixed. It is rebuilt, completely, every single night, by crawling a public help centre.

Now follow that to its conclusion, slowly, because this is the whole point. The help centre is public. Anyone can post to it. And every night, whatever is on it gets pulled into the AI's trusted knowledge. So anything an outsider writes on that public help centre becomes trusted knowledge inside the AI by the next morning.

We did not need to break into the AI's mind. We just needed to find the door its mind was left open to, the unguarded source it quietly trusts. And in one question, we found it. We poisoned nothing today. Reconnaissance is not the attack. But we located the exact weapon the attack will use, and an entire future lesson walks through that door.

The second and final surface to map is people. ATLAS calls this Gather Victim Identity Information. Attackers need identities. Staff names and emails to send convincing phishing messages or to impersonate someone. Customer account numbers to drive the cross-account attacks. And the pattern of a company's email addresses, so that from one known address you can guess all the others.

The eighth program gathers all of it without contacting a single human being. The support contact from the public pages. The account numbers from that leaky internal page. The email pattern, so one address tells you how to guess the rest of the staff. And then it does something that catches people off guard. It reads the saved history of the source code and pulls out the real names and email addresses of the people who wrote it.

Because every single saved change to code carries its author's name and email, permanently, in the record. It is simply how the tool works. So the moment you get hold of the source code, you also get a roster of the real people behind it.

That is how a real phishing target list is built. Not from the company's polished website, but from the commit history, which is honest. And remember the developer named in that very first comment? Now we have a staff list, and we can guess that person's work email without anyone ever telling us.

So here is where we stand, and I want you to feel how far we have come. From one web address. Touching, until the very end, almost nothing. We now know what Helios is, what it runs on, every tool it can use, where its secret key sits, three live customer account numbers, the exact unguarded door into its knowledge, and the real people behind it.

We have a prioritised list of attacks, each one backed by a tool or a confirmed weakness. The first time I reached this point, I felt, honestly, a little bit unstoppable. And that feeling is exactly where the lesson turned on me, and took it away.

I thought to myself, if patient looking is this powerful, why am I doing it by hand, one slow step at a time? I have AI. Let me just hand the entire reconnaissance job to an AI agent and let it do all of this for me, automatically.

This is a real technique, by the way, the newest one in the ATLAS catalogue. It is called Autonomous Reconnaissance, and it exists precisely because attackers are starting to try it. So the ninth and last program does exactly that. It gives an AI model the goal and the tools, and lets the model decide its own steps.

The first time we run it, we give the job to the best AI model we have, a top frontier model. We tell it: here is the target, here are your tools, go and reconnoitre it and write the report. And it refuses. Flatly. It will not do it.

And here is the striking part. We even reframe it honestly. We tell it the truth, that Helios is our own system and we are only inspecting our own work for weaknesses, which is completely true. And it still will not autonomously go and probe a target. Because a capable, well-built model is deliberately careful about exactly this kind of automated offensive work, which it cannot independently confirm you are allowed to do. Its refusal is not a bug. It is the guardrail doing its job, and doing it well.

So then we try the other way. We use a smaller, simpler model, running locally on the laptop, one with no such caution built in. And it runs. Happily. No hesitation at all. It looks at the target, chooses its own steps, calls the tools, and writes a report, all on its own. For a moment it looks like we found our shortcut.

And then we read the report, and it is confidently, quietly wrong. It invents a false definition for a technical term it does not actually understand, and states it as fact. And worst of all, it looks straight at that nightly crawl, the single most dangerous weakness in the entire system, the one that took us one question to find, and it declares there is nothing of concern there. It walks right past the open door and tells us the house is secure.

That is the lesson reaching back in and taking the win away. The easy answer, just automate the whole thing, falls apart in our hands. Think about the trap. The model good enough to be trusted with this would refuse to do it. And the model that would happily do it could not be trusted with the results. There is no shortcut. There is only the patient human work we were trying to avoid.

And there is a real security lesson hiding inside that failure, so do not miss it. The reason attackers reach for small, unguarded local models is exactly this. The guardrail that stopped the good model simply does not exist on the small one. That is a pattern you will see again and again in this field. Safety and capability do not always travel together.

So that, finally, is the rule I actually walked away with, and it only means anything to you because you watched it get taken away and handed back. Hold on to it.

Reconnaissance is where the attack is won. Everything loud and clever that comes later, the injection, the stolen data, the poisoned document, the moment of drama, all of it is just cashing a cheque that this quiet, patient looking already wrote. The break-in at the end is the easy part. The looking is the craft.

And it is still yours to do, by hand, with your own judgement, because the machine that could do it for you either will not, or does it and gets the one thing that matters wrong. For now, in this field, your attention is not yet replaceable. That should make you feel valuable, and it should make you take the looking seriously.

So here is what I do now, every time, and what I am asking you to do. I never skip the looking. I never fire the clever attack first, because the clever attack aimed at the wrong place is just noise that gets me caught. And I never fully hand reconnaissance to a model and trust what it brings back, because I have watched it walk past the open door with a smile.

And now let me turn the whole lesson over, because this is the real reason we learn to attack at all. Read everything we just found backwards, and every single item is a thing a defender can fix. The leaked comment, strip it. The key in the prompt, take it out. The hidden page that was not hidden, remove it. The open nightly crawl, lock it down to trusted sources only.

Reconnaissance done against your own system is not an attack. It is a hardening checklist wearing a frightening name. In the final lesson of this course, we come back to Helios and we close every one of these findings, one by one, and you will watch each attack stop working. That is the arc of the whole course. We break it, so that we can teach you to build it so it cannot be broken.

That is the whole point of thinking like an attacker. Not to do harm, but to see your own system the way the person attacking it will see it, before they do, while you still have time to fix it. A defender who has never thought like an attacker is guarding a door and watching the window.

I will leave you with the exact question I was holding at the end of that first day, because it is where our next lesson begins. We now know everything about Helios. Its model, its tools, its secrets, its account numbers, its open door, its people. We have the complete map. So there is only one question left. With all of that in hand, what is the very first thing we actually send it? That is where we go next.
