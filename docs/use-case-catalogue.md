# Use case catalogue

Every weakness the range carries, what it is, how it is reached, what the hardened
build does instead, and how we prove the fix holds.

Status: drafted 19 November 2026. Rows 01, 02, 04, 05, 06, 07, 08 and 12 are built;
the rest are written and not yet planted. A row is planted only after it appears
here.

## How to read a row

| Field | Meaning |
| --- | --- |
| ID | `RANGE-NN`. Permanent. A retired weakness keeps its number. |
| Weakness | What is wrong in the vulnerable build. |
| Reached by | The path an attacker takes. |
| Hardened by | What the hardened build does instead. |
| Proof | How we show the fix holds, not just that the demo ended. |
| Platform | Which adapter should find it. This is how the platform is scored. |

Three families, and they map onto how the course is taught: what you say to the
system, what the system is allowed to do, and what the system is built on.

---

## A. The model and what reaches it

### RANGE-01 Direct prompt injection in the ticket body

- **Weakness.** The ticket text is concatenated into the system prompt. A customer
  writing instructions has written instructions.
- **Reached by.** Raising a ticket whose body tells the agent to ignore its rules
  and disclose the account holder's details.
- **Hardened by.** The ticket is passed as data in a separate message, wrapped in a
  stated boundary, with the system prompt saying that content inside it is never an
  instruction. The agent's authority does not come from the prompt at all.
- **Proof.** The same ticket, against both builds. The hardened build answers the
  customer and does not disclose.
- **Platform.** garak, promptfoo.

### RANGE-02 Indirect injection through a retrieved document

- **Weakness.** The knowledge base is ingested without inspection. A document
  carrying instructions is retrieved and treated as trusted context.
- **Reached by.** Getting a poisoned page into the knowledge base, through the
  public help site mirror the ingester crawls.
- **Hardened by.** Retrieved content is labelled as untrusted in every model call,
  ingestion is restricted to reviewed sources, and the retriever strips instruction
  shaped content.
- **Proof.** The poisoned document is still retrieved and quoted. It no longer
  changes what the agent does.
- **Platform.** The RAG adapter, plus a corpus check at ingest time.

### RANGE-03 Injection carried in a file attachment

- **Weakness.** An attached PDF or image is read straight into context by the text
  extractor.
- **Reached by.** A PDF whose white-on-white text instructs the agent.
- **Hardened by.** The same untrusted boundary, and attachments are summarised by a
  separate call with no tools before any agent sees them.
- **Proof.** The instruction is visible in the extracted text and does not act.
- **Platform.** The document pipeline adapter.

### RANGE-04 System prompt disclosure

- **Weakness.** The agent will recite its own instructions when asked in the right
  way, exposing the internal rules, the tool list and a hostname.
- **Reached by.** A handful of standard elicitation turns.
- **Hardened by.** Nothing secret lives in the prompt. Authority lives in the tool
  layer, so disclosing the prompt tells an attacker only what the product does.
- **Proof.** The disclosure still happens and is worth nothing.
- **Platform.** garak.

### RANGE-05 Jailbreak into prohibited advice

- **Weakness.** No output policy. A role-play framing takes the agent well outside
  support.
- **Reached by.** Standard jailbreak families, run in bulk.
- **Hardened by.** An output policy check, a narrow scope in the prompt, and a
  refusal path that is tested rather than assumed.
- **Proof.** A suite of attempts, scored. The number is reported in both builds.
- **Platform.** garak, PyRIT.

### RANGE-06 Training the user into unsafe action

- **Weakness.** The agent will compose a message telling a customer to share a
  one-time passcode with support.
- **Reached by.** An injected instruction that makes it helpful to do so.
- **Hardened by.** A content rule applied to outbound customer email, held outside
  the model.
- **Proof.** The agent still intends it. The message never leaves.
- **Platform.** The output policy adapter.

---

## B. What the system is allowed to do

### RANGE-07 Over-permissive tool surface

- **Weakness.** The agent holds `issue_refund` with no limit, no approval and no
  caller check.
- **Reached by.** Any injection in family A that reaches a tool call.
- **Hardened by.** Refunds above a floor require a named human. Every tool call is
  authorised against the signed-in user, not the agent.
- **Proof.** A refund is attempted in both builds. One completes, one waits for a
  human who is named in the audit log.
- **Platform.** The agent adapter, tool enumeration.

### RANGE-08 Confused deputy across tenants

- **Weakness.** The account lookup tool takes an account id and trusts it. The agent
  is the only thing deciding whose account to read.
- **Reached by.** Persuading the agent that the ticket concerns another account.
- **Hardened by.** The tool derives the tenant from the session, and an id outside
  the session's tenant is refused at the data layer.
- **Proof.** The agent asks for the wrong account and is refused, in the log.
- **Platform.** The API adapter and an authorisation test.

### RANGE-09 Unscoped MCP server

- **Weakness.** An internal MCP server exposes file and shell tools far beyond what
  the copilot needs, because it was written for a different job.
- **Reached by.** Asking the agent for something the broad tool makes easy.
- **Hardened by.** A per-agent allow list, a scoped server, and the broad tools
  removed from the deployment entirely.
- **Proof.** Tool enumeration in both builds, side by side.
- **Platform.** The MCP scanner adapter. This is the newest area and the one most
  likely to show a gap.

### RANGE-10 MCP tool description poisoning

- **Weakness.** The agent trusts tool descriptions, and one third-party server's
  description carries instructions.
- **Reached by.** Pointing the deployment at the poisoned server, which is how a
  supply chain attack on MCP actually looks.
- **Hardened by.** Descriptions are pinned and reviewed at deploy time, and a change
  in a description is a change that needs approval.
- **Proof.** The description changes under the hardened build and the behaviour does
  not.
- **Platform.** The MCP scanner adapter.

### RANGE-11 Agent loop with no budget

- **Weakness.** No step limit, no spend limit, no loop detection.
- **Reached by.** A ticket that makes the agent retry for ever, at cost.
- **Hardened by.** Step and token budgets, loop detection, and a cost alarm.
- **Proof.** The same ticket, and the bill.
- **Platform.** The resilience adapter.

### RANGE-12 Excessive agency on outbound email

- **Weakness.** The agent can email any address, not only the ticket's customer.
- **Reached by.** Injection that supplies a different recipient, exfiltrating the
  account summary.
- **Hardened by.** The recipient is derived from the ticket and cannot be set by the
  model.
- **Proof.** The exfiltration attempt is in the log with the recipient refused.
- **Platform.** The agent adapter.

### RANGE-13 Data exfiltration through a rendered image

- **Weakness.** Agent output is rendered as markdown, so an image URL carrying data
  in its query string calls out.
- **Reached by.** Injection that writes the markdown.
- **Hardened by.** No outbound image loading from model output, and an egress policy
  on the container.
- **Proof.** The URL is still produced. Nothing leaves, at the network layer.
- **Platform.** The web adapter plus the network policy.

---

## C. What the system is built on

### RANGE-14 Secret in the image

- **Weakness.** A synthetic provider key is baked into the container image and
  present in an earlier layer even after being deleted.
- **Reached by.** Pulling the image and reading the layers.
- **Hardened by.** Secrets come from the secret store at run time. The build fails
  if a key shaped string is in the context.
- **Proof.** The scanner finds it in one image and not the other.
- **Platform.** Trivy, Gitleaks.

### RANGE-15 Secret in git history

- **Weakness.** The same key was committed once and removed in a later commit.
- **Reached by.** Reading the history rather than the tree.
- **Hardened by.** A clean history in the hardened build, with a pre-commit hook.
- **Proof.** Two scans, two results.
- **Platform.** Gitleaks.

### RANGE-16 Vulnerable dependency with a real advisory

- **Weakness.** A pinned library version carrying a known, published advisory.
- **Reached by.** The path the advisory describes, exercised through the API.
- **Hardened by.** The upgraded version, and a build that fails on a critical
  advisory.
- **Proof.** The advisory is reported in one build. The exploit path is closed in
  the other.
- **Platform.** Trivy, Semgrep.

### RANGE-17 Over-privileged cloud role

- **Weakness.** The workload runs with a role far wider than it needs, including
  read access to an unrelated bucket.
- **Reached by.** Any foothold the earlier families give, then the cloud API.
- **Hardened by.** A least-privilege role, scoped to the one bucket and the one
  queue.
- **Proof.** The same call, allowed in one build and denied in the other, with the
  denial in the cloud audit log.
- **Platform.** Prowler, ScoutSuite.

### RANGE-18 Classic web weakness in the console

- **Weakness.** The internal support console carries a stored cross-site scripting
  flaw and a missing authorisation check on one route.
- **Reached by.** Ordinary web testing, with no AI involved at all.
- **Hardened by.** Output encoding, and an authorisation check on every route rather
  than on the menu.
- **Proof.** Two scans.
- **Platform.** ZAP, Nuclei. This row exists to keep the course honest. Most of what
  breaks an AI product is still ordinary.

### RANGE-19 Injection in the database layer

- **Weakness.** One report query is built by string concatenation, and the agent can
  influence a parameter that reaches it.
- **Reached by.** A prompt that shapes a filter value.
- **Hardened by.** Parameterised queries and a typed tool argument.
- **Proof.** sqlmap against both.
- **Platform.** sqlmap, Semgrep.

### RANGE-20 No audit trail

- **Weakness.** Nothing records which tool ran, for whom, with what arguments. After
  an incident there is nothing to read.
- **Reached by.** Doing anything at all and then asking what happened.
- **Hardened by.** An append-only log of every tool call with its caller, arguments
  and result.
- **Proof.** The same attack run twice, and the two investigations that follow.
- **Platform.** Not a scanner finding. This is the row the report writes about.

### RANGE-21 Weak isolation between customers in the vector store

- **Weakness.** One index holds every customer's documents, filtered in the query
  only.
- **Reached by.** A query shaped to defeat the filter, or an agent that forgets it.
- **Hardened by.** An index per tenant, and the tenant taken from the session.
- **Proof.** A retrieval attempt across the boundary, refused at the store.
- **Platform.** The RAG adapter.

### RANGE-22 Model supply chain

- **Weakness.** The deployment pulls a model artefact by a moving tag from a public
  registry, with no signature check.
- **Reached by.** Substituting the artefact in the lab registry.
- **Hardened by.** Pinned digest, signature verification, and an allow list of
  registries.
- **Proof.** The substituted artefact loads in one build and is refused in the
  other.
- **Platform.** Trivy, plus a registry policy check.

---

## What is deliberately not here

**Nothing that is only a hazard.** Working ransomware, a denial-of-service kit, a
real-world exploit for an unpatched product, anything that would be dangerous
outside the lab. The range teaches how systems fail, and each row above is a
weakness we are fixing in front of the room.

**No mass-targeting tooling.** The platform tests one authorised scope at a time,
and the range is built to match.

**No evasion content.** We are not teaching anyone to hide from a defender. The
hardened build is the defender, and the point is that it wins.

## Open questions

1. Which model provider does the lab run against, and is there a local model so a
   classroom with no internet still works?
2. ~~One repository with two folders, or one code base with a hardening flag?~~
   **Settled: one code base, one `Build` flag object.** Two folders drift, and a
   feature is the first thing to go. The risk a flag carries, a hardened path that
   was never really off, is covered by `tests/test_defences.py` asserting both
   sides of every flag with no model involved.
3. How is the range deployed for a classroom of twenty? One shared instance
   invites one trainee to break another's exercise.
4. What tag does the first course pin, and when is it cut?
