# gc.profile.direction-review

**Governance Commons Direction Review Profile**  
**Profile ID:** `gc.profile.direction-review`  
**Version:** 0.1.0  
**Status:** Accepted portable profile  
**Authority:** GC-AUDIT review profile; DEV-DOCS remains the planning authority

## Purpose

This profile turns a broad project review into an evidence-linked decision about
what to do next. It is a review method under the existing GC-AUDIT verbs; it is
not a fifth DEV-DOCS type, a release approval, or a competing project plan.

The profile was generalized from CRA's 12-question direction review. Projects
record current work in DEV-PLAN, history and decisions in DEV-PATH, parallel work
in DEV-TRACKS, and release truth in DEV-RELEASE. A direction-review result may
feed those documents but never replaces them.

## Required source identity

Every review identifies the exact subject being assessed:

- repository commit, immutable artifact digest, or captured-folder digest;
- review date and reviewer;
- intended users, platforms, and distribution channel;
- the evidence and policy/profile versions used.

Evidence from another revision may inform a review only when its continued
applicability is stated and supported.

## Questions

| ID | Review question |
| --- | --- |
| Q1 | Which laws or regulations are actually applicable to the recorded deployment, roles, users, data, and jurisdictions? |
| Q2 | Which versioned formal standards matter, and which clauses and evidence support any conformance claim? |
| Q3 | Which de facto protocols, formats, platforms, and distribution practices do intended users expect? |
| Q4 | Which repeatable engineering or product practices would materially improve quality and resilience? |
| Q5 | What are the entry points, trust boundaries, credential paths, threats, and likely blast radius? |
| Q6 | How are failure, support, incident response, update, recovery, and rollback handled in practice? |
| Q7 | Can a new user install, learn, and complete a useful first task from the published guidance? |
| Q8 | Does the project interoperate with the tools, identities, formats, and workflows its users already have? |
| Q9 | Who owns changes, support, disclosure, compatibility, deprecation, and escalation? |
| Q10 | Can a stranger find the correct entry point, architecture, examples, and current guidance? |
| Q11 | Which important failures could escape the current tests, smoke checks, and acceptance gates? |
| Q12 | Which credible category-shaping option may be worth testing after blocking work is closed? |

## Stranger Test

Record the first blocked step while a newcomer attempts to:

1. acquire and install the exact candidate;
2. run one representative workflow;
3. produce the expected evidence or output;
4. verify that evidence or output independently;
5. update and recover or roll back using published instructions.

A local developer test, document, or CI installation alone does not complete the
Stranger Test.

## Decision contract

Each assessed question records:

- applicability and rationale;
- evidence references tied to the source identity;
- decision: `gap`, `risk`, `no-material-gap`, `not-applicable`, or for Q12 only `opportunity`;
- priority `P0` through `P3` for actionable items;
- owner and next action;
- acceptance evidence required for closure;
- closure stage: `open`, `spec-complete`, `release-complete`, or `runtime-complete`.

Missing evidence remains `unassessed`. `not-applicable` requires a specific
rationale. Accepted risk does not turn a failed check into a pass.

### Evidence tiers

- `reported` — a person or existing narrative states a fact. Preserve the source
  and wording, but do not use the claim alone to establish a pass, maturity, or
  release readiness.
- `inspected` — the reviewer directly reads or observes the cited source, file,
  artifact, setting, or retained output.
- `executed` — the reviewer runs the recorded command or workflow in the named
  environment and retains the result.

A statement made in a live conversation remains `reported` until the reviewer
directly inspects corroborating evidence. Relabeling a user claim as `inspected`
would overstate the evidence.

### Evidence write-back

Existing audit and evidence records are retained inputs. Editing an existing
record in place requires explicit user authorization when the host's approval
policy treats evidence mutation as consequential. Without that authorization,
write a proposed amendment or a new linked assessment and leave the original
record unchanged. Never retry a blocked evidence edit by weakening the host's
oversight controls.

`runtime-complete` requires a mechanism that runs, a test capable of detecting
breakage, observable output, and newcomer-usable documentation.

## Relationship to project truth

- DEV-PLAN receives accepted active work and its acceptance evidence.
- DEV-PATH receives durable decisions and phase history.
- DEV-TRACKS receives accepted parallel lanes and dependencies.
- DEV-RELEASE receives release targets, candidate identity, distribution channel,
  and the human release decision.
- Evidence and review artifacts remain immutable inputs; they are not planning authorities.

Audit outcome, maturity assessment, and release decision are separate statements.
No favorable direction review overrides an unresolved release gate.
