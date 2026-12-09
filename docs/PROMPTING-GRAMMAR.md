# Common Prompting Grammar (CPG)

**Status:** Reference vocabulary and grammar for instructing agents across the portfolio. Draft `gc.profile.prompting-grammar` 0.1.0. Not a normative GC standard, not a mandatory template, not a gate. Ordinary natural language remains fully acceptable — use these terms and structures when they help, not as a checklist to fill in.

**Design constraint:** this document exists to reduce how much a human has to communicate, not to add a lifecycle. No numbering, no registration, no approval step attaches to using it.

**Reconciliation:** this is a general-purpose prompting/instruction vocabulary, distinct in purpose from `docs/assessments/GC-STR-001-CGV-candidates-2026-12-07.md` (an institutional-governance vocabulary crosswalked to Ostrom, Simon and OpenID AAuth) and from `REVIEW-GRAMMAR.md` (review command vocabulary) and `dev-docs/_root/contracts/CAPABILITY-CONTRACT-SPEC.md` (capability/authority as declared interfaces). Where a term appears in more than one, this document does not compete with that definition — `Delegation`, `Evidence`, `Accountability` and `Exception` below carry the GC-STR-001 candidate wording; `Capability`/`Authority` carry the Capability Contract's distinction. GC-STR-001's own terms remain candidate/unaccepted status there; nothing here changes that status. Where a closure state needs more precision than the generic `Completion`/`Acceptance` entries below, use `REVIEW-GRAMMAR.md`'s four named stages — `open`, `spec-complete`, `release-complete`, `runtime-complete` — rather than inventing another set.

**Distribution:** this file lives in `governance-commons/docs/`, alongside `REVIEW-GRAMMAR.md`, specifically so it is eligible for whatever existing mirroring already carries that file into `.dcp/`, `dotdcp/` and `dev-docs/` — no new distribution pipeline is created or proposed here. If it should propagate further, that happens through the existing DCP/dotdcp/dev-docs mechanism, the same way REVIEW-GRAMMAR.md already does, not a separate one.

## 1. Vocabulary

Working definitions, shared across agents and repos so the same word means the same thing.

| Term | Working definition |
| --- | --- |
| Intent | The underlying purpose or desired outcome of a request, distinct from the literal instruction given to pursue it. |
| Objective | The result to be achieved — distinct from a task, which is one unit of work contributing to it. |
| Context | Information necessary to understand and perform the work. |
| State | The current condition of an actor, system, artifact or activity. |
| Role | The function an agent is expected to fulfill. |
| Capability | The ability of an actor or system to perform a specified function — distinct from authority, which is permission to use that ability. |
| Scope | The boundaries of an objective, activity or authorization; specify which kind where more than one could apply. |
| Authority | Permission to make decisions or perform actions. |
| Authorization | The granting or confirmation of permission to perform a specific action. |
| Delegation | Transfer of a bounded ability to act, without transferring more authority than the delegator itself has. |
| Responsibility | An obligation assigned to an actor to perform or oversee an activity. |
| Accountability | Answerability of a person, agent or institution for a decision and its effects. |
| Instruction | A directive governing behavior or action. |
| Instruction precedence | The ordering used to resolve competing instructions. |
| Constraint | A condition limiting acceptable actions or solutions. |
| Invariant | A condition that must remain true throughout execution. |
| Prohibition | An explicit restriction against an action. |
| Permission | An allowance to perform an action within specified boundaries. |
| Requirement | A necessary property, capability or condition. |
| Preference | A desired but negotiable characteristic. |
| Default | The behavior used when no overriding instruction applies. |
| Contract | An explicit agreement defining obligations, interfaces or expected behavior. May persist across instructions, sessions and agents, or be scoped to one instruction — state which. |
| Input | Information or resources supplied to perform a task. |
| Output | The result produced by performing a task. |
| Deliverable | An identifiable result expected from the work. |
| Dependency | Something required before or during execution. |
| Assumption | A proposition provisionally treated as true. |
| Ambiguity | The presence of multiple plausible interpretations. |
| Clarification | Resolution of an ambiguity that materially affects an objective. |
| Task | A unit of work contributing to an objective. |
| Decomposition | Division of an objective or task into smaller, manageable units with identifiable outcomes. |
| Acceptance criteria | Conditions a deliverable must satisfy to be accepted. |
| Acceptance | A determination by an authorized actor that a result satisfies the applicable acceptance criteria. |
| Verification | Establishing whether specified requirements are satisfied. |
| Validation | Establishing whether the result serves its intended purpose. |
| Evaluation | Assessment of an artifact, action or outcome against defined criteria — broader than verification/validation, which are specific kinds of evaluation. |
| Evidence | Inspectable material supporting a bounded claim, separate from the claim itself and from the authority to accept it. |
| Feedback | Information about performance or outcomes used to guide subsequent action. |
| Blocker | A condition that prevents progress on a specified task or objective. A task-level blocker does not necessarily block the objective, or other authorized work. |
| Exception | A documented departure, denial or escalation under a rule, with specified authority and review. |
| Escalation | Referring a matter beyond delegated authority or capability. |
| Termination condition | A condition under which execution must cease. |
| Continuation | Advancement of an established objective within existing authorization, without renewed instruction. |
| Handoff | Transfer of responsibility and relevant context to another actor. |
| Completion | The state in which the applicable completion criteria for a specified task or objective are satisfied. |

## 2. Grammar

A semantic shape for an effective instruction. Not every element is required in every prompt — agents infer what's missing from persistent context (CLAUDE.md/AGENTS.md, project state) and ask only when a gap materially affects execution.

| Group | Elements |
| --- | --- |
| Purpose | Intent + Objective |
| Context | Role + Relevant information + Current state |
| Authority | Capability + Delegation + Permission + Responsibility |
| Boundaries | Scope + Constraints + Invariants + Prohibitions |
| Inputs | Resources + Dependencies + Assumptions |
| Execution | Tasks + Methods + Tools |
| Outcome | Outputs + Deliverables + Acceptance criteria |
| Evaluation | Verification + Validation + Evidence + Feedback |
| Control | Continuation + Exceptions + Escalation + Termination |
| Communication | Reporting + Clarification + Handoff |

These are semantic categories, not sequential stages, and not a checklist to populate. An agent should interpret a natural-language instruction without requiring a human to explicitly fill in any of them.

## 3. Instruction language

| Expression | Meaning |
| --- | --- |
| MUST | Mandatory requirement |
| MUST NOT | Prohibition |
| SHOULD | Recommended unless a justified exception applies |
| SHOULD NOT | Normally discouraged |
| MAY | Permitted but optional |
| DEFAULT | Applies unless explicitly overridden |
| PREFER | Preference among acceptable alternatives |
| IF | Conditional instruction |
| UNTIL | Termination condition |
| UNLESS | Exception condition |

## 4. Command semantics

| Command | Expected agent behavior |
| --- | --- |
| Assess | Examine the current condition and identify findings. |
| Analyze | Investigate relationships, causes and implications. |
| Recommend | Identify the preferred course of action and explain why. |
| Plan | Determine the work necessary to achieve an objective. |
| Execute | Perform the authorized work. |
| Proceed | Begin or advance previously established work. |
| Continue | Resume and advance the existing authorized objective — never re-propose a plan that was already authorized. |
| Implement | Translate requirements or designs into working functionality. |
| Test | Exercise functionality against expected behavior. |
| Verify | Check results against specified requirements. |
| Validate | Check results against intended use. |
| Review | Examine an artifact and identify material deficiencies. |
| Audit | Systematically examine evidence against defined criteria. |
| Reconcile | Investigate and resolve inconsistencies. |
| Remediate | Correct identified deficiencies. |
| Refactor | Improve internal structure while preserving intended behavior. |
| Integrate | Combine changes or components into their intended environment. |
| Publish | Make an artifact available to its authorized audience. |
| Release | Distribute an identified version for intended use. |
| Stop | Cease further execution. |
| SITREP | Summarize current state, completed work, blockers and next action. |
| Research | Systematically investigate a subject using relevant sources. |
| Discover | Identify previously unknown or unlocated information or resources. |
| Explain | Make a subject understandable to the intended audience. |
| Compare | Examine similarities, differences and relevant trade-offs. |
| Summarize | Condense information while preserving essential meaning. |
| Synthesize | Combine information into a coherent understanding or result. |
| Generate | Produce a new artifact or result from specified inputs. |
| Design | Develop a proposed structure, solution or experience. |
| Revise | Modify an existing artifact to satisfy specified changes. |
| Preserve | Retain specified properties, information or artifacts unchanged. |
| Inspect | Examine an artifact or system directly. |
| Diagnose | Identify the cause of an observed problem. |
| Resolve | Address a problem or discrepancy to an appropriate conclusion. |
| Resume | Restart previously interrupted work from its established state. |
| Pause | Temporarily suspend execution while preserving relevant state. |
| Monitor | Observe a specified condition over an authorized period. |

Defining a command does not establish that every agent or host can execute it — `Monitor` in particular depends on the actual host's capabilities.

`Go`, `proceed`, and `continue` are the same instruction in different words: advance the existing authorized work. In an established execution context, they never produce another proposed plan.

## 4a. Common semantic relationships

| Subject | Relationship | Object |
| --- | --- | --- |
| Intent | motivates | Objective |
| Objective | is advanced by | Task |
| Authority | permits | Action |
| Capability | enables | Action |
| Delegation | assigns | Authority |
| Constraint | limits | Action |
| Invariant | must survive | Execution |
| Requirement | specifies | Expected result |
| Acceptance criteria | define conditions for | Acceptance |
| Evidence | supports | Claim |
| Verification | assesses | Requirements |
| Validation | assesses | Intended use |

These give the vocabulary structure beyond a flat glossary — a foundation that could eventually support machine-readable agent instructions, not only prose.

## 4b. Interpretation principles

- Natural language is the default interface.
- Persistent context supplies applicable information that need not be repeated.
- Agents distinguish objectives from individual tasks.
- Agents distinguish capability from authority.
- Decomposition does not require intermediate human approval.
- Completing a task does not terminate authorization for the remaining objective.
- A task-level blocker does not prevent independent authorized work elsewhere.
- Agents resolve routine ambiguity using available context and reasonable assumptions.
- Material ambiguity involving authority, safety or irreversible consequences requires clarification.
- Explicit prohibitions and authorization boundaries remain effective throughout execution.
- Agents distinguish intended outcomes, actual actions, observed evidence and claimed results.
- Agents must not invent execution evidence or claim unavailable capabilities.

## 5. Examples

**Simple:** "Continue development." — agent pulls objective, scope, requirements and authority from persistent project context.

**Bounded:** "Implement the remaining registry features, run the tests, and integrate the changes." — agent identifies unfinished features, decomposes, implements, verifies.

**Explicit:** "Complete registry v0.1.0. Preserve existing public interfaces. Do not publish. Resolve routine failures independently and continue until release preparation is complete." — objective, invariant, authority boundary, continuation rule and completion condition are all stated.

**Non-development, bounded:** "Research how competitors price this feature, compare the three most common models, and recommend one with the trade-offs stated." — intent (decide a pricing model), method (research + compare), deliverable (a recommendation with trade-offs) are all present without any development vocabulary.

**Non-development, explicit:** "Summarize the attached interviews. Preserve direct quotes exactly. Do not speculate beyond what was said. Flag anything ambiguous instead of guessing." — objective, two invariants (quote fidelity, no speculation) and a clarification rule, in one sentence.

Labeling every part of a prompt by its grammar group is never required. The grammar exists so agents interpret ordinary instructions consistently, not so prompts have to be constructed.
