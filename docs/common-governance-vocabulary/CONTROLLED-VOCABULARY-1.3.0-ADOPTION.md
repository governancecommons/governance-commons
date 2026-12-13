# CGV controlled edition 1.3.0 — adoption record

**Status:** Proposed MINOR change. Adoption pending a maintainer decision at the exact artifact hash below. Until that decision is recorded, [edition 1.2.0](CONTROLLED-VOCABULARY-1.2.0.md) governs.

**Basis:** On 12 December 2026, in the #GovernanceCommons Claude project, the maintainer wrote "im ready to keep going" [sic] in a thread opened for the next CGV step after 1.2.0: research of the institutional grammar sources and a draft edition with *rule* and *norm*. That message directed drafting only; it is not a decision to adopt. Edition 1.3.0 builds on edition 1.2.0, adopted on 12 December 2026 as recorded in its [adoption record](CONTROLLED-VOCABULARY-1.2.0-ADOPTION.md), on the [semantic foundation candidate 0.2.0](SEMANTIC-FOUNDATION-CANDIDATE-0.2.0.md), and on D03 of the [D01–D06 decision](REVIEW-DECISION-2026-12-12.md), which deferred *rule* and *norm* pending direct review of the institutional grammar primary source.

## Terms added

| ID | Term | Origin | Change from candidate wording |
| --- | --- | --- | --- |
| CGV-T-0025 | Rule | Register (O, S); candidate 0.1.0 `rule`; candidate 0.2.0 `adopted-rule` and deferred `rule` | Covers rules in form and rules in use. The rule and norm line is drawn by institutional backing, not by sentence syntax. Covers constitutive content as well as obligations, prohibitions, and permissions. Candidate 0.1.0's requirement of an adoption decision is dropped because it excluded rules in use. `adopted-rule` maps to *rule in form*, with no separate ID. |
| CGV-T-0026 | Rule-in-use | Pilot; framework draft; candidates 0.1.0 and 0.2.0 | Narrowed from "institutional expectation or constraint" to a rule whose backing is the practice. The observation requirements are kept. The broader IAD usage, covering the whole working set, is mapped to three CGV terms. |
| CGV-T-0027 | Norm | Register (O); candidate 0.2.0 deferred `norm` | Shared expectation of must, must not, or may with no assigned response to breach and no establishment under a governing source. Excludes *standard* and *average* senses. |
| CGV-T-0028 | Shared strategy | Register (O) | Regular way of acting with no deontic content. Regularity never becomes a norm or rule without evidence of the new expectation or backing. |
| CGV-T-0029 | Obligation | Register (C, E) | Source may be a rule, a norm, or an act such as a decision or agreement, and must be recorded. The register's "under an identified rule" is widened so that the informal duty to account in `CGV-T-0001` is not narrowed. |
| CGV-T-0030 | Prohibition | Register (P) | Negative counterpart of obligation. Keeps the register's point that a lower-level permission cannot silently override it. A technical block is not by that fact an institutional prohibition. |

Each entry in the edition states its definition, distinctions, positive and negative example, and source, as the policy requires for a MINOR addition. Identifiers are assigned sequentially from `CGV-T-0025`, with *rule* first because the other five are defined against it.

## Design choices for the maintainer's review

1. **Rule and norm are distinguished by backing, not syntax.** Crawford and Ostrom classify a statement as a rule when it adds an "or else" to a norm, and a proper "or else" needs a monitor whose role is itself set by a norm or rule. GC keeps the substance of that line: a rule has an institutionally assigned response to breach, or an effect on validity, and a norm does not. GC departs from Crawford and Ostrom's acceptance that a law with no stated "or else" is a norm, and does not adopt Schlüter and Theesfeld's continuum of sanctions. GC does not apply it sentence by sentence, because the sanction can be stated elsewhere, and an adopted rule in form is backed by its governing source even where no sanction is written. The alternative, strict syntactic classification, would classify many adopted GC policy statements, which rarely state a sanction, as norms.
2. **Rule includes rules in use.** This fixes the earlier wording that required an adoption decision. A rule can be in form, in use, or both. Being in use does not make a rule legitimate or valid under the governing source, and it does not amend, repeal, or waive a conflicting rule in form.
3. **Rule includes constitutive content.** Provisions that establish positions, powers, or procedures, such as the charter's authority table, are rules. This follows Institutional Grammar 2.0 and keeps `CGV-T-0013` Authority's "governing source" within the same vocabulary.
4. **Rule-in-use is narrowed to rules.** Many IAD sources use *rules-in-use* for every rule, norm, and shared strategy in a setting. CGV keeps the three apart so that "it is done this way" is not read as "it must be done this way."
5. **Obligation and prohibition accept norm sources, but permission does not.** Obligation and prohibition can arise from a norm, informally, because `CGV-T-0001` allows a formal or informal duty to account. `CGV-T-0009` Permission is unchanged: it arises only from an authorization or an applicable rule. A norm's "may" is described as acceptable conduct, not permission.
6. **Shared strategy gets its own ID.** Without it, the vocabulary has no term for a regularity that carries no obligation, and that is the most common misreading in the register and the grammar candidate's Example B.
7. **No ID for institutional statement, rule in form, or "or else."** These are explained in the entries. *Prescription* stays an uncontrolled word.

## Sources

Citations use published pagination. OpenAlex was used to verify each journal citation's DOI, volume, issue, and page range.

| Source | Verification | What it supports |
| --- | --- | --- |
| Sue E. S. Crawford and Elinor Ostrom, "A Grammar of Institutions," *American Political Science Review* 89(3), 1995, pp. 582–600, [doi:10.2307/2082975](https://doi.org/10.2307/2082975) | **Read in full** from a copy the maintainer supplied on 13 December 2026 (JSTOR personal-use copy; short excerpts only, not added to the repository). The reading is recorded in governance-commons-research, Research 003 Addendum 01, §2.3. | p. 584: the three statement types and the cumulative AIC, ADIC, ADICO syntax. p. 585: the deontic values and permission as constituting actions and positions. p. 586: the three qualifications for an or else, and institutional consequences as an or else. p. 587: delta parameters. p. 588: a written law without an or else can be a norm. p. 597, note 1: the constitutive character of rules. |
| Elinor Ostrom, *Understanding Institutional Diversity*, Princeton University Press, 2005, [doi:10.1515/9781400831739](https://doi.org/10.1515/9781400831739). OpenAlex lists the e-book as 2006. Chapter 5 reprints the grammar at pp. 137–174. | **Not read.** Page references are as cited by Cole (2017) and McGinnis (2020). | "Working rules" (p. 19, cited by Cole). |
| Christopher K. Frantz and Saba Siddiki, "Institutional Grammar 2.0: A specification for encoding and analyzing institutional design," *Public Administration* 99(2), 2021, pp. 222–247, [doi:10.1111/padm.12719](https://doi.org/10.1111/padm.12719) | **Read in full** as the accepted manuscript in the NTNU repository. Passages are cited by section, because the manuscript's pages do not match the published pages. | Section 2: the strategy, norm, and rule syntax and the three deontic values; sanctions stated elsewhere, leading to misclassification. Section 3: the Deontic unchanged, and the Or else as a nested consequential statement. Section 4: constitutive statements. |
| Achim Schlüter and Insa Theesfeld, "The grammar of institutions: The challenge of distinguishing between strategies, norms, and rules," *Rationality and Society* 22(4), 2010, pp. 445–475, [doi:10.1177/1043463110377299](https://doi.org/10.1177/1043463110377299) | **Abstract only.** Cited for the published argument; page references in the entries go to the 2008 version below. | Or elses as formal sanctions, as distinct from delta parameters. |
| Achim Schlüter and Insa Theesfeld, "The Grammar of Institutions: The Challenge to Distinguish Between Norms and Rules," conference paper, 2008, 20 pp., [Digital Library of the Commons](https://dlc.dlib.indiana.edu/dlc/handle/10535/762) | **Read in full** from a copy the maintainer supplied on 12 December 2026, the same size as the file in the Digital Library of the Commons. Printed page numbers match the PDF pages. | p. 3: Crawford and Ostrom's three conditions for a proper or else (1995, p. 586; Ostrom 2005, p. 150). pp. 3–4: fines and delta parameters. p. 6: a law without an or else would be a norm (1995, p. 588). pp. 7–10: the difficulty of the or else criterion and the proposed continuum of sanctions. |
| Daniel H. Cole, "Laws, norms, and the Institutional Analysis and Development framework," *Journal of Institutional Economics* 13(4), 2017, pp. 829–847, [doi:10.1017/S1744137417000030](https://doi.org/10.1017/S1744137417000030) | **Read in full** (open access, publisher HTML). Cited by section. | Section 3: rules in form and rules in use, the risk of reading rules in use as making written rules irrelevant, and the preference for *working rules*. Conclusion: Ostrom's rule-type examples draw mostly on formal legal rules. |
| Michael D. McGinnis, "Updated Guide to IAD and the Language of the Ostrom Workshop," version 2h, revised 21 September 2020, Indiana University (working guide, not peer reviewed) | Read through a summarizing fetch tool, not quoted. | Norms lack an or else because no position is assigned to sanction (section 14.4). The chapter 5 reprint pages. |

**Verification limit.** D03 deferred *rule* and *norm* pending direct review of the full primary source. For the 1995 article, that condition is now met: the article was read in full, and the entries cite pp. 584–588 directly. The reading changed source notes only, not definitions. Schlüter and Theesfeld's paraphrase of the three or-else conditions (2008, p. 3) is right in substance but loose in wording, so the entries now use the article's own wording. The 2005 book is still not read; its chapter 5 reprints the 1995 article, and the only other page used from it (p. 19, working rules) enters through Cole (2017). No entry claims ADICO compatibility, and `CGV-T-0025` still departs from the article on purpose, as design choice 1 states.

## Dependency review

The policy requires review of existing controlled terms when a word they use becomes controlled. Each finding below is that the existing entry's reading does not narrow or change. If the maintainer disagrees with any finding, that entry's change is MAJOR and this edition must be renumbered 2.0.0 with a MAJOR change record.

- **Rule in `CGV-T-0006` Approval.** "Silence, acknowledgment, and a passing automated check are not approval unless an applicable rule gives them that effect." The word was uncontrolled, and its ordinary meaning already reached practiced rules as well as written ones. Approval still requires the applicable decision right (`CGV-T-0005`), assigned under a governing source. A rule in use can give silence effect only where it applies under that decision right, and whether it applies is a separate claim. No narrowing. **This is the finding most worth checking:** if the maintainer wants only rules in form to give silence that effect, `CGV-T-0006` needs a MAJOR change instead.
- **Standing rule in `CGV-T-0009` Permission and `CGV-T-0015` Authorization.** *Standing rule* stays uncontrolled. Read with `CGV-T-0025`, it is a rule that applies to a class of cases without a case-specific act. A rule in use can be one, but it cannot supply permission against a conflicting rule in form, and `CGV-T-0009` still requires the permission's source and kind to be identified. No narrowing.
- **Obligations in `CGV-T-0013` Authority.** "Creating, changing, or ending permissions or obligations" matches `CGV-T-0029`, which counts an act that has effect under a governing source as an obligation source.
- **Obliged and duty in `CGV-T-0001` Accountability and `CGV-T-0008` Responsibility.** `CGV-T-0029` was widened to accept rule, norm, and act sources so that it covers Bovens' formal and informal obligations. Responsibility is a kind of obligation under the new entry, and its definition is unchanged.
- **Rule in `CGV-T-0019` to `CGV-T-0021`.** "The applicable rule or path," "a pathway the rule itself provides," and "otherwise applicable rule" read the same with the controlled term. `CGV-T-0021` deferred whether a pattern of waivers shows a rule in use to "the deferred rule work"; `CGV-T-0026` answers that repetition alone does not.
- **Prohibition and forbid.** No existing entry uses these words.
- **Norm and strategy.** No existing entry uses these words.

Words still uncontrolled that 1.3.0 definitions rely on, for review when they are adopted: *prescription*, *setting*, *participants*, *institutional backing*, *position*, *non-compliance*, *effect*, *period*, *observation method* (0025 to 0028), *agreement* (0029), together with those listed in the 1.2.0 record. If adopting one of them narrows or changes how an entry reads, that is a MAJOR change to the entry.

## Not adopted

Every other candidate term and all relationships remain candidates. They include institutional statement, rule-on-paper or rule in form as a separate concept, `adopted-rule` as a separate concept, institutional levels (constitutional, collective-choice, operational), observed practice, and the grammar candidate's analysis record. The [institutional grammar candidate](INSTITUTIONAL-GRAMMAR-CANDIDATE.md) is not amended by this edition. Its open question 1 is partly answered by the sources above.

## Compatibility impact

Additive. `CGV-T-0001` to `CGV-T-0024` are unchanged. No component contract uses a CGV identifier. Uses citing 1.2.0 remain valid for that edition.

## Proposed artifact

SHA-256 of `CONTROLLED-VOCABULARY-1.3.0.md` as proposed: `CFB40C5A97E87595315307CF2C2A9E36653D66B8971E3B5AFDCD63B049F0A65F`. The hash is computed over the file as committed, with LF line endings. Any edit before the decision changes the hash and must be recorded here.

**Revisions before decision:** The first proposed text, at commit `d4e9cc4`, had hash `D971A1B02DDD882498B773651701369782866CA0697F21C01641075AEC84319F`. Commit `8cb1965` replaced secondary page citations to Crawford and Ostrom (1995) with direct citations after the article was read in full, in the source notes of `CGV-T-0025` and `CGV-T-0027` to `CGV-T-0029`. No definition changed. The hash above reflects that revision.

## Decision

Maintainer decision (AL:2, [charter authority table](../charter.md)):

- [ ] Adopt edition 1.3.0 at the hash above, adding `CGV-T-0025` to `CGV-T-0030`.

Decision date and source: pending. Record only the maintainer's own words. An assistant's text, or a review the maintainer shares, is not a decision source.
