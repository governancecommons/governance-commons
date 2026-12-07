# Governance Commons review grammar

**Status:** Repository workflow guidance under the draft `gc.profile.review-grammar` 0.1.0 profile. This file does not accept that profile as a normative GC standard.

## Commands

| Command | Required action |
| --- | --- |
| normalize | State the governing source and reconcile format or terminology without changing meaning. |
| validate | Run declared structural or contract checks and report exact results. |
| verify | Check an observed claim against the identified artifact revision and evidence. |
| trace | Follow source, decision, requirement, implementation and evidence identifiers in both directions. |
| adversarial audit | Try plausible counterexamples and failure cases against the stated scope. |
| meta-audit | Check whether an earlier review used the right scope, authority and evidence. |
| authority audit | Identify who can decide, adopt, publish and close each item. |
| registry audit | Check stable IDs, versions, owners, links, status and unresolved references. |
| de-stale | Recheck time-sensitive status and replace outdated pointers with dated evidence. |
| close the loop | Record a disposition for every finding, its proof and the remaining next action. |

## Review order and closure

A **first-order review** checks the target. A **second-order review** checks the first review and is a meta-audit. A **third-order review** checks the review process and its incentives; it is a process audit. None of these labels implies that an independent reviewer participated.

Use **open** when action or evidence remains. Use **spec-complete** only when the approved specification change is present and checked. Use **release-complete** only when release conditions for the named audience are verified. Use **runtime-complete** only when observed runtime behavior is verified against the named version. These states are distinct and may not be inferred from one another.

Every review output records **scope**, **findings**, **evidence**, **validation**, and **next action**. Cite exact paths, revisions and test results where available. Record failed or unrun checks explicitly. A passing format check does not prove functional behavior, adoption or conformance.
