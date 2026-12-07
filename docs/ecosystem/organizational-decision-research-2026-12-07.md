# Organizational decision and institutional research — 2026-12-07

**Status:** Non-normative source review. This document does not amend a GC specification, establish conformance, or claim endorsement by any cited organization.

## Question and method

How can organizational decision theory and institutional analysis help examine human oversight, authority, and interoperability in agent systems? This review distinguishes each source's domain from a possible GC application. A possible application is a research inference until an owning specification adopts and validates it.

## Primary sources and bounded findings

| Source | Finding relevant to the question | Transfer limit |
| --- | --- | --- |
| Herbert A. Simon, [“A Behavioral Model of Rational Choice” (1955)](https://iiif.library.cmu.edu/file/Simon_box00063_fld04838_bdl0001_doc0001/Simon_box00063_fld04838_bdl0001_doc0001.pdf) and [“Theories of Bounded Rationality” (1972)](https://iiif.library.cmu.edu/file/Simon_box00065_fld05032_bdl0001_doc0001/Simon_box00065_fld05032_bdl0001_doc0001.pdf) | A decision model should account for limits on information, computation, and search, and distinguish descriptive from prescriptive claims. | Human bounded rationality is not a psychological model of an AI agent. |
| Simon, [“The Architecture of Complexity” (1962)](https://iiif.library.cmu.edu/file/Simon_box00064_fld04924_bdl0001_doc0001/Simon_box00064_fld04924_bdl0001_doc0001.pdf) | Nearly decomposable systems can have stronger interactions within subsystems than between them. | Modular software is not automatically a legitimate or independent decision center. |
| Simon, [“Designing Organizations for an Information-Rich World” (1971)](https://iiif.library.cmu.edu/file/Simon_box00055_fld04178_bdl0002_doc0001/Simon_box00055_fld04178_bdl0002_doc0001.pdf) and [“From Substantive to Procedural Rationality” (1976)](https://www.cambridge.org/core/books/method-and-appraisal-in-economics/from-substantive-to-procedural-rationality/0AECE5DE29F9F8DDE3F6CC3647F69422) | Human attention is scarce; the process of arriving at a decision deserves examination alongside its result. | A short approval screen or recorded process alone does not establish meaningful oversight or a good outcome. |
| Elinor Ostrom, [“A General Framework for Analyzing Sustainability of Social-Ecological Systems” (2009)](https://pubmed.ncbi.nlm.nih.gov/19628857/) and [Nobel lecture (2009)](https://www.nobelprize.org/uploads/2018/06/ostrom_lecture.pdf) | Shared analytical categories and attention to diverse, multiple centers of decision making can help compare institutional arrangements. | Her empirical cases concern human social and resource systems, not GC software. |
| Sue Crawford and Elinor Ostrom, [“A Grammar of Institutions”](https://www.cambridge.org/core/journals/american-political-science-review/article/grammar-of-institutions/7D37CD3BC5ED2D9FD57D2EE292958F47) | Institutional statements can be analyzed as rules, norms, and strategies with different implications. | The grammar is an analytical method; a GC machine-readable rule would need its own semantics and tests. |

The [2025 historical analysis by Massimo Cervesato](https://www.cambridge.org/core/journals/journal-of-institutional-economics/article/elinor-ostrom-reader-of-herbert-a-simon-the-sciences-of-the-artificial-as-a-methodological-guide-to-deal-with-complexity/BB069C3F317EB38F6CAD02897CDB1AD2) argues that Simon's complexity method influenced Ostrom's institutional work. That is an interpretation of their relationship, not evidence that their theories are interchangeable. Simon focuses on decision processes and system structure; Ostrom's institutional program also studies collective action, rules in use, and variation across governance arrangements.

## Application questions for existing GC assets

| Existing asset | Research question | Evidence needed before changing it |
| --- | --- | --- |
| Agent Dossier, Agent Matrix, Agent Team Protocol | Who supplies identity, decision premises, a capability grant, approval, and revocation? Which principal has each decision right? | Field-level comparison with the owning specification revisions and allow/deny examples. |
| Governance Record and Portal | Can a human reviewer see the proposed act, authority source, alternatives, uncertainty, and consequences with usable effort? | Representative user task and decision trace; a confirmation event alone is insufficient. |
| ConformanceReport and GC-AUDIT | Does a check observe the relevant behavior, or merely validate a record shape? | Exact target revision, method, observed result, and unresolved conditions. |
| The [public-boundary RFC](../../rfcs/RFC-0001-public-boundary-model.md) | Do independently versioned specifications have explicit and testable interfaces? | A source-pinned crosswalk and consumer verification, not a broad ecosystem claim. |

These questions preserve the existing distinction between source, interpretation, proposal, authority decision, implementation, and assurance. They propose no new mandatory field or release gate.

## Other disciplinary and standards lenses

Institutional economics examines incentives and collective action; sociology examines legitimacy, power, and institutional pressure; organizational theory examines authority and coordination; cognitive science examines human decision limits; complexity science examines coupling and adaptation; ethics examines dignity, autonomy, and accountability; computer science examines protocol and identity interfaces; assurance engineering examines what can actually be verified. The [National Academies' interdisciplinary research definition](https://www.nationalacademies.org/read/11153/chapter/12) calls for integration of perspectives, not just a list of disciplines. A concrete GC change should state where these lenses disagree.

Relevant external work is active and overlaps GC questions. The [OpenID Foundation's Agent Auth Working Group](https://openid.net/announcing-the-agent-auth-aauth-working-group/) was announced on 2026-11-24 with identity, authorization, supervision, and delegation in scope; its initial drafts are for working-group consideration. NIST [announced its AI Agent Standards Initiative](https://www.nist.gov/news-events/news/2026/02/announcing-ai-agent-standards-initiative-interoperable-and-secure) in February 2026. The [W3C Agent Identity Registry Protocol Community Group](https://www.w3.org/community/agent-identity/) is a Community Group, not a W3C Recommendation. These are research and crosswalk targets, not evidence of GC compatibility, affiliation, or conformance.

## Research disposition

The sources support asking more precise questions about decision rights, human attention, institutional boundaries, and evidence. They do not by themselves justify changing the GC charter or specifications. The next bounded technical assessment is an exact, version-pinned allow/deny delegation case across an existing Agent Dossier, Agent Matrix, and Agent Team Protocol interface, with the relevant OpenID draft pinned separately. Record mismatches and unknowns as well as matches.
