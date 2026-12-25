# CLARUS — Market and Competitor Research

**Deliverable:** 4. Competitor Research
**Phase 1 Task:** 02
**Sources accessed:** December 2026. Product features and plans change; re-check before using in slides.

---

## 1. Research method

- Reviewed official product pages, official help docs and support pages for each platform.
- Used credible research for statistics (PMI reports, a peer-reviewed requirements-change case study).
- Did **not** invent statistics. Where evidence is weak or contested, this is stated.
- Product descriptions below are mostly vendor statements, not independent tests.
- Limitation labels are used only where a source states a constraint; otherwise the cell says "Not verified".

---

## 2. Comparison table

| Platform | Main purpose | Target users | Key features | Advantages | Limitations (sourced) | How CLARUS differs |
|---|---|---|---|---|---|---|
| **Fiverr** | Online marketplace to find and hire freelancers for digital services | Clients and freelancers | Service listings ("Gigs"), packages, portfolios, reviews, messaging, custom offers | Simple buying flow; huge supply; reviews help trust | "Request to order" is not available on all Gigs; packages and revision counts are set by the seller (Fiverr help) | CLARUS is not a marketplace. It checks the clarity of the request **before** hiring, and works outside any marketplace. |
| **Upwork** | Marketplace connecting clients and freelancers for contracts | Clients and freelancers | Job posts, proposals, profiles, interviews, contracts, milestones, hourly and fixed-price work, AI prompts to draft a job post | Strong contract and payment protection (conditional) | Client is responsible for vetting talent, "negotiating scope, communicating needs" and overseeing work; dispute support is limited; payment protection has conditions (Upwork support) | CLARUS does the scoping thinking for the user. It does not match, hire or pay freelancers. |
| **Jira (Atlassian)** | Work and project tracking used by software teams | Development teams, managers | Work items, boards, backlogs, workflows, reporting, integrations, some AI features | Widely used; flexible workflows; strong team planning | Atlassian describes Jira as primarily an issue/project tracker; requirements management is done with Confluence together with Jira (Atlassian support, 8 Apr 2025) | CLARUS is not a task tracker. It turns a raw client message into structured requirements, evidence and questions **before** any backlog exists. |
| **Notion** | Connected workspace: docs, wikis, databases, projects | Individuals and teams | Structured docs, databases, templates, collaboration, Notion AI for search/summaries/drafting | Flexible; templates for PRDs and briefs; cheap for small teams | Notion says AI can output incorrect, biased or outdated information; AI access depends on plan and credits; connectors are for finding/summarising, not complex analysis (Notion help) | Notion gives you a blank or template page. CLARUS gives a fixed, evidence-checked analysis with statuses and no fabricated proof. |
| **Jama Connect** | Requirements and engineering management platform | Product, systems and software teams in engineering organisations | Requirements authoring, live traceability, baselines, reviews, test and risk management, AI requirement-quality feedback (Jama features page) | Strong traceability and compliance support; AI quality guidance | Aimed at complex, multidisciplinary product programs. Self-hosted deployment needs dedicated servers and database setup; support is limited to supported configurations (Jama support) | CLARUS is lightweight, web-based and made for a single small request. It targets the first conversation, not full lifecycle traceability. |
| **IBM Engineering Requirements Management DOORS** | Requirements management for complex, high-compliance systems engineering | Large engineering enterprises (aerospace, defence, medical devices, automotive) | Requirement modules, traceability, baselines, change control, links to design and test, electronic signatures (IBM docs) | Mature and powerful for regulated programs | Classic DOORS client runs on Windows; requires administrator setup and licensing; web-access topology has documented limits for production scale (IBM docs) | CLARUS needs no install, no training and no company IT setup. It is for freelancers and small teams. |
| **Modern Requirements (Modern Requirements4DevOps)** | Requirements management inside Azure DevOps | Teams already using Azure DevOps | Structured requirement docs, reviews, traceability, baselines, AI assistance (vendor page) | Deep integration for Azure DevOps users | Native to Azure DevOps; version and browser compatibility constraints listed by vendor | CLARUS is stand-alone and tool-agnostic. It works from the client's message, not from an existing backlog. |
| **Reqi** | Requirements management for regulated engineering projects and supply chains | Engineering and supply chain teams | Shared requirements register, ownership/status/compliance views, traceability, REX AI assistant for requirement quality and document extraction | AI assistant plus traceability in one system | REX uses third-party AI with token-based limits; terms require users to review and verify AI output (Reqi terms) | CLARUS focuses on informal **client messages** and clarification questions, not on compliance registers. |
| **ChatPRD** | AI workspace for product managers to write PRDs | Product managers and product teams | Turns rough notes into a PRD, reviews drafts, project context, handoff to other tools (ChatPRD docs) | Fast PRD drafting; good for established product teams | ChatPRD's own guidance says users should check numbers, dates and customer claims against sources; some integrations vary by plan (ChatPRD docs) | CLARUS is built around **evidence from one source message**: quotes are checked by Python code, not by trust in the AI. Its output is for freelancer-client scoping, not internal PRDs. |
| **Requirement Yogi** | Requirements add-on for Atlassian Confluence and Jira | Teams writing specs in Confluence | Requirements in Confluence pages, links to Jira and tests, traceability matrices and reports | Good fit for teams already in the Atlassian ecosystem | Requires Confluence/Jira; documented limitations, e.g., page-level permission limits and dynamic content not rendered in some views (Requirement Yogi docs) | CLARUS has no ecosystem lock-in, and it starts from an unstructured message instead of a spec page. |

---

## 3. Evidence on requirements problems (credible sources)

| Finding | Source | Notes and caveats |
|---|---|---|
| 37% of 2014 respondents named inaccurate requirements gathering as a primary cause of project failure (up from 32% in 2013). About 5.1% of project/program spending wasted due to poor requirements management. | PMI, *Requirements Management — A Core Competency for Project and Program Success* (2014) | Survey-based research report; not a law of nature. |
| 52% of projects in the prior 12 months experienced scope creep or uncontrolled scope changes (2018), up from 43% five years earlier. | PMI, *Pulse of the Profession 2018* | "Scope creep" follows PMI's survey framing. Does not prove ambiguity alone caused changes. |
| One 16-month government software project recorded 282 requirements changes costing 2,405.5 person-days, more than 50% of final project effort. | Springer, *Requirements Engineering* journal article, "Towards an understanding of the causes and effects of software requirements change: two case studies" (2012) | A single case study. Do not present as an average. |
| Standish CHAOS success/failure percentages | IEEE paper, "The rise and fall of the Chaos report figures" (2009) | A peer-reviewed critique warns the figures have methodological problems. **Do not quote CHAOS numbers in the presentation.** |

---

## 4. Similar hackathon projects (be honest)

A web search found several recent student-hackathon projects with a very similar idea (for example, GitHub projects named BriefReady and ClarityFlow, and an AI client-intake tool named ReqBrief). Many of them use React and the same Confirmed / Unclear / Missing pattern.

**What this means:**
- CLARUS must **not** claim to be the first platform of its kind.
- It shows the idea is relevant and current. CLARUS differs by stack (Django + Bootstrap 5), a beginner-friendly UX, and a simple client-and-freelancer workflow.
- The presentation should focus on what CLARUS does well: strict evidence checking, contradiction handling, clean UX and a complete working workflow.

---

## 5. Research gap

| Gap | Explanation |
|---|---|
| **Freelance marketplaces do not check clarity** | Fiverr and Upwork help clients find people. Scoping stays the client's job. |
| **Requirements tools are built for big engineering teams** | Jama and DOORS are powerful but too heavy and costly for a single freelance project. |
| **General AI drafting tools are not evidence-strict** | Notion AI and ChatPRD create documents, but their own docs warn users to verify output. They do not prove each requirement against the source phrase. |
| **No simple, accessible middle step for small projects** | There is little or no well-known tool that combines: unstructured client message → three-status requirements → verified quotes → contradiction flags → prioritised questions → editable brief, in a free/teaching-friendly Django app for freelancers and beginners. |

**Gap statement for the presentation:**

> Existing tools focus on hiring (marketplaces), tracking work (Jira), writing documents (Notion, ChatPRD) or managing large regulated requirement sets (Jama, DOORS). There is a gap for a simple, low-cost tool that helps a freelancer turn one vague client message into an **evidence-backed brief with honest open questions** before any work or contract starts.

**Validation plan:** The gap is a research finding from document review, not proven by user interviews. In Phase 2 / Phase 20, test CLARUS with at least 3–5 real freelancers or students, ask about their worst client requirement misunderstanding, and record the results.

---

## 6. Positioning statement

For freelancers, small teams and clients who start projects from informal messages, **CLARUS** is a requirement clarity tool that shows what the client actually said, what is unclear and what is missing, with proof from the client's own words. Unlike marketplaces and project trackers, CLARUS does not chase tasks, payments or documents. It stops assumptions before work begins.

---

## 7. References

1. Fiverr Help — How Fiverr works for clients: https://help.fiverr.com/hc/en-us/articles/360010558038-How-Fiverr-works-for-clients
2. Fiverr Help — Glossary of Fiverr terms: https://help.fiverr.com/hc/en-us/articles/360010452397-Glossary-of-Fiverr-terms
3. Upwork — How Upwork works for clients: https://www.upwork.com/i/how-it-works/client
4. Upwork Support — Roles and responsibilities on Upwork: https://support.upwork.com/hc/en-us/articles/19892282107411--Roles-and-responsibilities-on-Upwork
5. Upwork Support — How Upwork protects your payments: https://support.upwork.com/hc/en-us/articles/211062568-How-Upwork-protects-your-payments
6. Atlassian — Jira features: https://www.atlassian.com/software/jira/features
7. Atlassian Support — Using Jira for requirements management (8 Apr 2025): https://support.atlassian.com/jira/kb/using-jira-for-requirements-management
8. Notion — Product features: https://www.notion.com/en-US/product/features
9. Notion Help — Using Notion AI (AI caveats): https://www.notion.com/help/guides/using-notion-ai
10. Notion Help — Notion AI connectors (limitations): https://www.notion.com/help/notion-ai-connectors
11. Jama Software — Jama Connect features: https://www.jamasoftware.com/platform/jama-connect/features
12. Jama Support — Jama Connect self-hosted scope of support: https://support.jamasoftware.com/hc/en-us/articles/24072328211085-Jama-Connect-Self-Hosted-Scope-of-Support
13. IBM Docs — Overview of DOORS 9.7.2: https://www.ibm.com/docs/en/engineering-lifecycle-management-suite/doors/9.7.2?topic=engineering-requirements-management-doors-overview
14. IBM Docs — Installing the DOORS client: https://www.ibm.com/docs/en/engineering-lifecycle-management-suite/doors/9.7.2?topic=doors-installing-client
15. Modern Requirements — Modern Requirements4DevOps features: https://www.modernrequirements.com/products/modern-requirements4devops-features
16. Reqi — Product overview: https://reqi.io/ ; REX AI assistant: https://reqi.io/rex ; Terms: https://reqi.io/terms
17. ChatPRD — What is ChatPRD?: https://www.chatprd.ai/docs/what-is-chatprd
18. ChatPRD — Writing your first PRD (verification guidance): https://www.chatprd.ai/docs/writing-your-first-prd
19. Requirement Yogi — Product overview: https://requirementyogi.com/ ; Cloud docs: https://docs.requirementyogi.com/cloud ; Data Center limitations: https://docs.requirementyogi.com/data-center/limitations
20. PMI — *Requirements Management: A Core Competency for Project and Program Success* (2014): https://www.pmi.org/-/media/pmi/documents/public/pdf/learning/thought-leadership/pulse/requirements-management.pdf
21. PMI — *Pulse of the Profession 2018*: https://www.pmi.org/-/media/pmi/documents/public/pdf/learning/thought-leadership/pulse/pulse-of-the-profession-2018.pdf
22. PMI — Scope creep summary: https://www.pmi.org/learning/library/scope-creep-rising-11308
23. Springer — "Towards an understanding of the causes and effects of software requirements change: two case studies" (2012): https://link.springer.com/article/10.1007/s00766-012-0149-0
24. IEEE Xplore — "The rise and fall of the Chaos report figures" (2009): https://ieeexplore.ieee.org/abstract/document/5232804
25. Similar student projects found during search (examples, not endorsements): https://github.com/Siddu3457/BriefReady , https://clarityflow.cv/ , https://reqbrief.com/
