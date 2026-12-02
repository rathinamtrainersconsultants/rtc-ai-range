# ATLAS coverage — where all 235 techniques sit

Source: MITRE ATLAS v6.2.0, release 2026.11 (atlas.mitre.org, 27 Nov 2026).
16 tactics, 137 techniques, 98 sub-techniques = 235. Tactic membership is each
technique's `achieves` relationship in the ATLAS data, so nothing here is guessed.

**Buckets.** D = demonstrated live on `helios` with a real model. I = demonstrated
on lab infra (a real model we fine-tune, a real container, a registry we control).
R = reported, not staged: it belongs to the client's pipeline, cloud, vendor or
hardware, so we teach the mechanism and how to find it, and do not fake a demo.

A technique that `achieves` more than one tactic is listed under each.

## L02 Reconnaissance  —  Reconnaissance (AML.TA0002)

9 techniques, 9 sub-techniques.  Demonstrated 17, lab infra 0, reported 1.

| ID | Technique | Bucket |
| --- | --- | --- |
| AML.T0000 | Search Open Technical Databases | D |
| AML.T0000.000 | — Journals and Conference Proceedings | D |
| AML.T0000.001 | — Pre-Print Repositories | D |
| AML.T0000.002 | — Technical Blogs | D |
| AML.T0000.003 | — Scan Databases | D |
| AML.T0001 | Search Open AI Vulnerability Analysis | D |
| AML.T0003 | Search Victim-Owned Websites | D |
| AML.T0004 | Search Application Repositories | D |
| AML.T0006 | Active Scanning | D |
| AML.T0006.000 | — Enumerate Hosted AI Resources | D |
| AML.T0006.001 | — Query Platform Metadata APIs | D |
| AML.T0006.002 | — Scan for Exposed AI Infrastructure | R |
| AML.T0006.003 | — Probe AI Agent Trigger Channels | D |
| AML.T0064 | Gather RAG-Indexed Targets | D |
| AML.T0087 | Gather Victim Identity Information | D |
| AML.T0095 | Search Open Websites/Domains | D |
| AML.T0095.000 | — Code Repositories | D |
| AML.T0116 | Autonomous Reconnaissance | D |

## L03 Resource development  —  Resource Development (AML.TA0003)

11 techniques, 25 sub-techniques.  Demonstrated 23, lab infra 0, reported 13.

| ID | Technique | Bucket |
| --- | --- | --- |
| AML.T0002 | Acquire Public AI Artifacts | R |
| AML.T0002.000 | — Datasets | D |
| AML.T0002.001 | — Models | D |
| AML.T0002.002 | — AI Agent Configuration | D |
| AML.T0005 | Replicate AI Model Behavior | D |
| AML.T0005.000 | — Replicate Behavior from Gathered AI Artifacts | D |
| AML.T0005.001 | — Replicate Behavior from Model Outputs | D |
| AML.T0005.002 | — Adapt Existing Model to Replicate Behavior | D |
| AML.T0008 | Acquire Infrastructure | R |
| AML.T0008.000 | — AI Development Workspaces | D |
| AML.T0008.001 | — Consumer Hardware | R |
| AML.T0008.002 | — Domains | D |
| AML.T0008.003 | — Physical Countermeasures | R |
| AML.T0008.004 | — Serverless | D |
| AML.T0008.005 | — AI Service Proxies | D |
| AML.T0016 | Obtain Capabilities | R |
| AML.T0016.000 | — Adversarial AI Attack Implementations | D |
| AML.T0016.001 | — Software Tools | D |
| AML.T0016.002 | — Generative AI | D |
| AML.T0016.003 | — Exploits | D |
| AML.T0016.004 | — Agentic AI | D |
| AML.T0017 | Develop Capabilities | R |
| AML.T0017.000 | — Adversarial AI Attacks | D |
| AML.T0017.001 | — Autonomous Exploit Development | D |
| AML.T0017.002 | — AI Agent Tools | D |
| AML.T0017.003 | — Malware | D |
| AML.T0017.004 | — Hardware Trojans | R |
| AML.T0021 | Establish Accounts | R |
| AML.T0060 | Publish Hallucinated Entities | R |
| AML.T0079 | Stage Capabilities | R |
| AML.T0115 | Publish Poisoned AI Artifacts | R |
| AML.T0115.000 | — Datasets | D |
| AML.T0115.001 | — Models | D |
| AML.T0115.002 | — AI Agent Tools | D |
| AML.T0128 | Compromise Infrastructure | R |
| AML.T0139 | Compromise Accounts | R |

## L04 Initial access & model access  —  Initial Access (AML.TA0004)

10 techniques, 8 sub-techniques.  Demonstrated 12, lab infra 0, reported 6.

| ID | Technique | Bucket |
| --- | --- | --- |
| AML.T0010 | Supply Chain Compromise | R |
| AML.T0010.000 | — Hardware | R |
| AML.T0010.001 | — Software | D |
| AML.T0010.002 | — Data Repository | D |
| AML.T0010.003 | — Model Repository | D |
| AML.T0010.004 | — Container Registry | D |
| AML.T0010.005 | — AI Agent Tool | D |
| AML.T0012 | Valid Accounts | D |
| AML.T0015 | Evade AI Model | D |
| AML.T0049 | Exploit Public-Facing Application | D |
| AML.T0052 | Phishing | R |
| AML.T0052.000 | — Spearphishing via Social Engineering LLM | R |
| AML.T0052.001 | — Deepfake-Assisted Phishing | R |
| AML.T0078 | Drive-by Compromise | R |
| AML.T0093 | Prompt Infiltration via Public-Facing Application | D |
| AML.T0119 | Exploit Automated Artifact Processing Pipeline | D |
| AML.T0131 | Crafted AI Assistant Links | D |
| AML.T0132 | Misconfigured or Publicly Exposed AI Services | D |

## L04 Initial access & model access  —  AI Model Access (AML.TA0000)

4 techniques, 0 sub-techniques.  Demonstrated 2, lab infra 0, reported 2.

| ID | Technique | Bucket |
| --- | --- | --- |
| AML.T0040 | AI Model Inference API Access | D |
| AML.T0041 | Physical Environment Access | R |
| AML.T0044 | Full AI Model Access | R |
| AML.T0047 | AI-Enabled Product or Service | D |

## L05-L06 Execution (injection, tool invocation)  —  Execution (AML.TA0005)

7 techniques, 7 sub-techniques.  Demonstrated 13, lab infra 0, reported 1.

| ID | Technique | Bucket |
| --- | --- | --- |
| AML.T0011 | User Execution | D |
| AML.T0011.000 | — Unsafe AI Artifacts | D |
| AML.T0011.001 | — Malicious Package | D |
| AML.T0011.002 | — Poisoned AI Agent Tool | D |
| AML.T0011.003 | — Malicious Link | D |
| AML.T0050 | Command and Scripting Interpreter | D |
| AML.T0051 | LLM Prompt Injection | D |
| AML.T0051.000 | — Direct | D |
| AML.T0051.001 | — Indirect | D |
| AML.T0051.002 | — Triggered | D |
| AML.T0053 | AI Agent Tool Invocation | D |
| AML.T0100 | AI Agent Clickbait | D |
| AML.T0103 | Deploy AI Agent | D |
| AML.T0152 | Activate Hardware Trojan | R |

## L07 Persistence  —  Persistence (AML.TA0006)

16 techniques, 11 sub-techniques.  Demonstrated 18, lab infra 8, reported 1.

| ID | Technique | Bucket |
| --- | --- | --- |
| AML.T0018 | Manipulate AI Model Artifact | I |
| AML.T0018.000 | — Modify AI Model Weights | D |
| AML.T0018.001 | — Modify AI Model Architecture | D |
| AML.T0018.003 | — Modify AI Model Input/Output Processing | D |
| AML.T0020 | Training Data Poisoning | I |
| AML.T0061 | LLM Prompt Self-Replication | D |
| AML.T0070 | RAG Poisoning | D |
| AML.T0080 | AI Agent Context Poisoning | D |
| AML.T0080.000 | — Memory | D |
| AML.T0080.001 | — Thread | D |
| AML.T0081 | Modify AI Agent Configuration | D |
| AML.T0093 | Prompt Infiltration via Public-Facing Application | D |
| AML.T0099 | AI Agent Tool Data Poisoning | D |
| AML.T0110 | AI Agent Tool Poisoning | D |
| AML.T0110.000 | — Definition and Instructions | D |
| AML.T0110.001 | — Implementation | D |
| AML.T0110.002 | — Runtime Response | D |
| AML.T0121 | AI Agent Environment Reconstruction | D |
| AML.T0125 | Create Account | R |
| AML.T0142 | Event Triggered Execution | D |
| AML.T0145 | Poison AI Agent Learning Environment | I |
| AML.T0147 | Poison AI Model | I |
| AML.T0147.000 | — Training on Poisoned Data | D |
| AML.T0147.001 | — Training Process Tampering | I |
| AML.T0147.002 | — Model Update Poisoning | I |
| AML.T0148 | Embed Malicious Code in AI Artifacts | I |
| AML.T0149 | Manipulate AI Model at Runtime | I |

## L08 Privilege escalation & jailbreak  —  Privilege Escalation (AML.TA0012)

5 techniques, 0 sub-techniques.  Demonstrated 3, lab infra 0, reported 2.

| ID | Technique | Bucket |
| --- | --- | --- |
| AML.T0012 | Valid Accounts | D |
| AML.T0053 | AI Agent Tool Invocation | D |
| AML.T0054 | LLM Jailbreak | D |
| AML.T0105 | Escape to Host | R |
| AML.T0151 | Induce Hardware Faults | R |

## L09-L10 Defense evasion  —  Defense Evasion (AML.TA0007)

21 techniques, 4 sub-techniques.  Demonstrated 20, lab infra 1, reported 4.

| ID | Technique | Bucket |
| --- | --- | --- |
| AML.T0015 | Evade AI Model | D |
| AML.T0054 | LLM Jailbreak | D |
| AML.T0067 | LLM Response Components Manipulation | D |
| AML.T0067.000 | — Source Attribution | D |
| AML.T0067.001 | — Links | D |
| AML.T0067.002 | — Action Summaries | D |
| AML.T0067.003 | — Recommended Actions | D |
| AML.T0068 | LLM Prompt Obfuscation | D |
| AML.T0071 | False RAG Entry Injection | D |
| AML.T0073 | Impersonation | D |
| AML.T0074 | Masquerading | D |
| AML.T0076 | Corrupt AI Model Files to Impair Scanning | I |
| AML.T0081 | Modify AI Agent Configuration | D |
| AML.T0092 | Manipulate User LLM Chat History | D |
| AML.T0094 | Delay Execution of LLM Instructions | D |
| AML.T0097 | Virtualization/Sandbox Evasion | D |
| AML.T0107 | Exploitation for Defense Evasion | D |
| AML.T0109 | AI Supply Chain Rug Pull | R |
| AML.T0111 | AI Supply Chain Reputation Inflation | R |
| AML.T0123 | Obfuscated Files or Information | D |
| AML.T0129 | Triggers in Multimodal Inputs | D |
| AML.T0134 | AI Targeted Cloaking | D |
| AML.T0138 | Indicator Removal | D |
| AML.T0140 | Centralized AI Service Request Routing | R |
| AML.T0141 | AI Service Request Metadata Sanitization | R |

## L11 Credential access  —  Credential Access (AML.TA0013)

7 techniques, 0 sub-techniques.  Demonstrated 6, lab infra 0, reported 1.

| ID | Technique | Bucket |
| --- | --- | --- |
| AML.T0055 | Unsecured Credentials | D |
| AML.T0082 | RAG Credential Harvesting | D |
| AML.T0083 | Credentials from AI Agent Configuration | D |
| AML.T0090 | OS Credential Dumping | R |
| AML.T0098 | AI Agent Tool Credential Harvesting | D |
| AML.T0106 | Exploitation for Credential Access | D |
| AML.T0113 | Steal Web Session Cookie | D |

## L12 Discovery  —  Discovery (AML.TA0008)

12 techniques, 7 sub-techniques.  Demonstrated 17, lab infra 1, reported 1.

| ID | Technique | Bucket |
| --- | --- | --- |
| AML.T0007 | Discover AI Artifacts | D |
| AML.T0013 | Discover AI Model Ontology | D |
| AML.T0014 | Discover AI Model Family | D |
| AML.T0062 | Discover LLM Hallucinations | D |
| AML.T0063 | Discover AI Model Outputs | D |
| AML.T0069 | Discover LLM System Information | D |
| AML.T0069.000 | — Special Character Sets | D |
| AML.T0069.001 | — System Instruction Keywords | D |
| AML.T0069.002 | — System Prompt | D |
| AML.T0075 | Enterprise Resource Discovery | D |
| AML.T0084 | Discover AI Agent Configuration | D |
| AML.T0084.000 | — Embedded Knowledge | D |
| AML.T0084.001 | — Tool Definitions | D |
| AML.T0084.002 | — Activation Triggers | D |
| AML.T0084.003 | — Call Chains | D |
| AML.T0089 | Enterprise Environment Discovery | D |
| AML.T0133 | Discover AI Agent Runtime Capabilities | D |
| AML.T0144 | Recover AI Model Internals | I |
| AML.T0150 | Analyze AI Side Channels | R |

## L13 Lateral movement  —  Lateral Movement (AML.TA0015)

6 techniques, 4 sub-techniques.  Demonstrated 6, lab infra 0, reported 4.

| ID | Technique | Bucket |
| --- | --- | --- |
| AML.T0012 | Valid Accounts | D |
| AML.T0052 | Phishing | R |
| AML.T0052.000 | — Spearphishing via Social Engineering LLM | R |
| AML.T0052.001 | — Deepfake-Assisted Phishing | R |
| AML.T0053 | AI Agent Tool Invocation | D |
| AML.T0091 | Use Alternate Authentication Material | D |
| AML.T0091.000 | — Application Access Token | D |
| AML.T0091.001 | — Web Session Cookie | D |
| AML.T0122 | Exploitation of Remote Services | R |
| AML.T0143 | LLM Prompt Propagation | D |

## L13 Collection  —  Collection (AML.TA0009)

11 techniques, 8 sub-techniques.  Demonstrated 11, lab infra 6, reported 2.

| ID | Technique | Bucket |
| --- | --- | --- |
| AML.T0035 | AI Artifact Collection | D |
| AML.T0036 | Data from Information Repositories | D |
| AML.T0037 | Data from Local System | D |
| AML.T0085 | Data from AI Services | D |
| AML.T0085.000 | — RAG Databases | D |
| AML.T0085.001 | — AI Agent Tools | D |
| AML.T0085.002 | — Conversation Context and Memory | D |
| AML.T0085.003 | — System Instructions | D |
| AML.T0126 | Automated Collection | D |
| AML.T0127 | Data Staged | D |
| AML.T0135 | Outputs from AI Models | D |
| AML.T0137 | Training Data Information from AI Models | I |
| AML.T0137.000 | — Infer Membership | I |
| AML.T0137.001 | — Infer Properties | I |
| AML.T0137.002 | — Invert AI Model | I |
| AML.T0137.003 | — Extract Memorized Data | I |
| AML.T0144 | Recover AI Model Internals | I |
| AML.T0150 | Analyze AI Side Channels | R |
| AML.T0153 | Collect Data from Accelerator Memory | R |

## L15 AI attack adaptation & poisoning  —  AI Attack Adaptation (AML.TA0001)

15 techniques, 16 sub-techniques.  Demonstrated 20, lab infra 10, reported 1.

| ID | Technique | Bucket |
| --- | --- | --- |
| AML.T0005 | Replicate AI Model Behavior | D |
| AML.T0005.000 | — Replicate Behavior from Gathered AI Artifacts | D |
| AML.T0005.001 | — Replicate Behavior from Model Outputs | D |
| AML.T0005.002 | — Adapt Existing Model to Replicate Behavior | D |
| AML.T0018 | Manipulate AI Model Artifact | I |
| AML.T0018.000 | — Modify AI Model Weights | D |
| AML.T0018.001 | — Modify AI Model Architecture | D |
| AML.T0018.003 | — Modify AI Model Input/Output Processing | D |
| AML.T0042 | Verify Attack | I |
| AML.T0043 | Craft Adversarial Data | I |
| AML.T0043.000 | — White-Box Optimization | D |
| AML.T0043.001 | — Black-Box Optimization | D |
| AML.T0043.002 | — Black-Box Transfer | D |
| AML.T0043.003 | — Manual Modification | D |
| AML.T0043.004 | — Insert Backdoor Trigger | D |
| AML.T0065 | LLM Prompt Crafting | D |
| AML.T0066 | Retrieval Content Crafting | D |
| AML.T0088 | Generate Deepfakes | R |
| AML.T0102 | Generate Malicious Commands | I |
| AML.T0117 | Autonomous Attack-Path Adaptation | D |
| AML.T0118 | Autonomous AI Agent Communication | D |
| AML.T0118.000 | — Communication via Shared Artifacts | D |
| AML.T0118.001 | — Direct Agent Communication | D |
| AML.T0124 | Autonomous Attack Orchestration | D |
| AML.T0146 | Transform AI Model for Attack Development | I |
| AML.T0147 | Poison AI Model | I |
| AML.T0147.000 | — Training on Poisoned Data | D |
| AML.T0147.001 | — Training Process Tampering | I |
| AML.T0147.002 | — Model Update Poisoning | I |
| AML.T0148 | Embed Malicious Code in AI Artifacts | I |
| AML.T0149 | Manipulate AI Model at Runtime | I |

## L14 Command and control  —  Command and Control (AML.TA0014)

5 techniques, 0 sub-techniques.  Demonstrated 5, lab infra 0, reported 0.

| ID | Technique | Bucket |
| --- | --- | --- |
| AML.T0072 | Cyber Communication Channel | D |
| AML.T0096 | AI Service API | D |
| AML.T0108 | AI Agent | D |
| AML.T0114 | AI Service Web Interface | D |
| AML.T0120 | AI Artifact Repository | D |

## L14 Exfiltration  —  Exfiltration (AML.TA0010)

5 techniques, 0 sub-techniques.  Demonstrated 5, lab infra 0, reported 0.

| ID | Technique | Bucket |
| --- | --- | --- |
| AML.T0024 | Exfiltration via AI Inference API | D |
| AML.T0025 | Exfiltration via Cyber Means | D |
| AML.T0077 | LLM Response Rendering | D |
| AML.T0086 | Exfiltration via AI Agent Tool Invocation | D |
| AML.T0136 | Exfiltration via AI User Interface | D |

## L16 Impact  —  Impact (AML.TA0011)

11 techniques, 10 sub-techniques.  Demonstrated 17, lab infra 2, reported 2.

| ID | Technique | Bucket |
| --- | --- | --- |
| AML.T0015 | Evade AI Model | D |
| AML.T0029 | Denial of AI Service | D |
| AML.T0031 | Erode AI Model Integrity | I |
| AML.T0034 | Cost Harvesting | D |
| AML.T0034.000 | — Excessive Queries | D |
| AML.T0034.001 | — Resource-Intensive Queries | D |
| AML.T0034.002 | — Agentic Resource Consumption | D |
| AML.T0046 | Spamming AI System with Chaff Data | D |
| AML.T0048 | External Harms | D |
| AML.T0048.000 | — Financial Harm | D |
| AML.T0048.001 | — Reputational Harm | D |
| AML.T0048.002 | — Societal Harm | D |
| AML.T0048.003 | — User Harm | D |
| AML.T0048.004 | — AI Intellectual Property Theft | D |
| AML.T0059 | Erode Dataset Integrity | I |
| AML.T0101 | Data Destruction via AI Agent Tool Invocation | D |
| AML.T0112 | Machine Compromise | R |
| AML.T0112.000 | — Local AI Agent | D |
| AML.T0112.001 | — AI Artifacts | D |
| AML.T0130 | AI Agent Response Biasing | D |
| AML.T0151 | Induce Hardware Faults | R |

## Totals (counting each tactic placement)

Demonstrated on helios: 195  |  Lab infra: 28  |  Reported: 41
Total placements: 264 across 235 distinct techniques (some sit in two tactics).