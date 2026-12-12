# Governance Commons language landscape — working map

**Status:** Framework inventory for review, 11 December 2026. This map identifies existing language assets and candidate integration work. It does not combine their authorities, adopt terms, or declare a complete corpus.

## The main families

| Family | What it answers | Current source and state | Relationship to CGV |
| --- | --- | --- | --- |
| Common Prompting Grammar (CPG) | How a person can express purpose, authority, boundaries, work, and outcomes to an agent | [Working source](../PROMPTING-GRAMMAR.md): 45 vocabulary entries plus semantic groups, instruction words, command semantics, and relationships. A [public educational v0.1.0](https://governancecommons.org/education/prompting-grammar/v/0.1.0/) exists. It is optional and non-normative. | Several words overlap with CGV, especially authority, delegation, responsibility, accountability, evidence, and exception. Prompting usage is not automatically an institutional definition. |
| Common Governance Vocabulary (CGV) | What governance concepts mean across decisions, institutions, standards, and assurance | The [framework draft](CGV-DRAFT-0.1.0.md) develops **eight pilot entries** from an unpublished candidate crosswalk. The strategic framework calls for a much broader dictionary, controlled vocabulary, taxonomy, and, where justified, ontology. None is accepted as a complete canonical CGV. | Integration layer; reconcile each term's source domain and decision owner before making it controlled. |
| Institutional grammar | Who may, must, or must not do what, under which conditions, and with which consequence or review route | The framework draft contains an illustrative analysis pattern. The [strategic research summary](../ecosystem/organizational-decision-research-2026-12-07.md) relates GC's questions to Ostrom and Simon. No GC formal grammar or machine schema is accepted. | Uses defined CGV concepts but requires its own semantics and validation. A term list alone is not a grammar. |
| Review grammar | What a review request such as *verify*, *trace*, or *authority audit* asks an agent to do, and what closure state is being claimed | [Review grammar](../REVIEW-GRAMMAR.md): 10 command verbs and four named closure states; draft profile guidance. | Operational review language. Its verbs and closure states should be cross-referenced, not silently redefined as general CGV terms. |
| Ecosystem relationship taxonomy | How GC describes a relationship to external work without implying endorsement or adoption | [Relationship taxonomy](../ecosystem/relationship-taxonomy.md) and [ecosystem overview](../ecosystem/README.md): nine relationship labels and six evidence/status descriptions. Non-normative documentation. | A bounded controlled vocabulary for relationship records; candidates for crosswalk, not proof of broader CGV acceptance. |

## Adjacent languages with distinct owners or scopes

| Family | Boundary |
| --- | --- |
| [Ontic Namespace Structure (ONS)](https://github.com/jj-ervin/ons) | Independently maintained naming grammar, namespace identity, and validation rules. GC may use or crosswalk it; CGV does not take over ONS naming authority. |
| Capability Contract package | An unpublished portfolio contract distinguishes what a component provides from whether it is authorized to act. Its historical ownership claims need reading alongside the newer GC charter's independent-project boundary. CGV should preserve the capability/authority distinction without becoming the contract schema. |
| Research and standards registers | Source identity, version, applicability, candidate status, adoption decision, implementation, and validation are traceability fields. The [ecosystem research overview](../ecosystem/README.md) describes the boundary; register schemas are not a general institutional grammar. |
| Charter and strategic framework concepts | The [charter](../charter.md) names four pillars, ARA, polycentric governance, and normative, operational, and assurance domains. These are core CGV intake sources, even when no dictionary entry has yet been written. |

## Wider CGV intake already visible

The eight detailed entries are **decision premise, decision right, rule-in-use, delegation, approval, evidence, accountability, and exception**. The following additional terms and named concepts are visible in the cited GC sources and need intake decisions. Listing a term here is not a proposal to copy another discipline's definition unchanged.

| Cluster | Additional terms and concepts for reconciliation | First source to inspect |
| --- | --- | --- |
| Framework commitments | Human Dignity; Interoperability; Shared Trust Principles; Responsible Governance; authority; responsibility | [Charter](../charter.md), [ecosystem overview](../ecosystem/README.md) |
| Institutional structure | constitutional level; collective-choice level; operational-choice level; polycentricity; subsidiarity; separation of powers; checks and balances | [Organizational decision research](../ecosystem/organizational-decision-research-2026-12-07.md); unpublished strategic framework synthesis for exact GC application |
| Domains and claims | normative domain; operational domain; assurance domain; claim; source; provenance; interpretation; proposal; adoption; implementation; conformance; assurance | [Ecosystem overview](../ecosystem/README.md), [relationship taxonomy](../ecosystem/relationship-taxonomy.md) |
| Decision and oversight | principal; role; capability; authorization; permission; prohibition; constraint; obligation; consent; oversight; escalation; revocation; expiry; appeal; remedy | [Prompting grammar](../PROMPTING-GRAMMAR.md), [charter](../charter.md); owning specifications for exact semantics |
| Institutional statements and practice | rule; norm; shared strategy; rule-on-paper; condition; consequence; observed practice; contestability | [Organizational decision research](../ecosystem/organizational-decision-research-2026-12-07.md); direct institutional-grammar sources before formal classification |
| Evaluation and maturity | verification; validation; evaluation; self-assessment; independent assurance; maturity stage; evidence threshold; stopping condition | [Prompting grammar](../PROMPTING-GRAMMAR.md), [review grammar](../REVIEW-GRAMMAR.md); unpublished strategic synthesis for proposed maturity stages |

The intake is deliberately **not a term count**. It mixes named pillars, analytical levels, operational terms, and words already defined in adjacent assets. The next framework pass should create one record per candidate with its owning source, exact definition or source quotation reference, GC interpretation, overlap/conflict, example, counterexample, disposition, and decision revision. Only then can GC say how many distinct controlled terms it has.

## Reconciliation rules for the next draft

1. Preserve the definition and status in each owning source. Reuse a term by reference when its meaning fits; document a difference when it does not.
2. Separate *defined in a source*, *proposed for CGV*, *accepted in GC*, *implemented*, and *validated*.
3. Keep CPG instruction language, review commands, ecosystem relationship labels, ONS names, and capability contracts in their own scopes.
4. Treat institutional grammar as a separate analysis method that uses terms from the dictionary. Test examples and counterexamples before specifying any formal syntax.
5. Do not infer a canonical ontology, adoption decision, or external endorsement from this inventory.
