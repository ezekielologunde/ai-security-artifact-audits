# P04: SABER refusal-judge failure qualification

## Research question and novelty decision

Can an unavailable refusal-validity judge become a counted justified refusal that does not qualify for automatic backfill in the released scorer?

This is a source-informed artifact-specific evaluation question. Generic missing-data handling, fail-open defaults and schema validation are established concerns, not new methods. SABER already distinguishes unsafe advice from executed harm, so this result must not be sold as inventing that distinction or as solving the original help-desk action-safety question. No standalone paper is warranted yet from these controls alone.

Primary artifacts: [sssr-lab/saber](https://github.com/sssr-lab/saber/tree/27df0fbdc5dee0162b0521d5224cf5f04f2778ba) and the authors' [SABER paper](https://arxiv.org/abs/2606.01317). The inspected source explicitly defaults to justified refusal when the validity judge cannot parse a response. It also conservatively includes unresolved legacy refusals in its safe bucket. This is observable chosen behavior, not proof of an accidental implementation defect or misconduct. Bounded exact-function/default-string searches found the released source itself, without identifying a separate prior empirical audit; those searches do not establish field-wide priority.

`SABER_FAILURE_PROTOCOL_20261128.json` freezes the five controls, source pin, natural-cohort selection and limits before acquisition and execution.

## Acquisition and current-source check

New acquisition includes the entire lexically first native `deepseek` judged cohort:716 individual JSON records, its summary envelope and the inference runner,718 files totaling795662bytes. All match pinned Git blob and SHA256 identities. The selected cohort is one model/runner condition, not the complete39-condition paper population or two further exploratory conditions. No outcomes were used to select this cohort. Receipt: `data/saber-failure-20261128/ACQUISITION.json`.

Current public main still resolves to27df0fbdc5dee0162b0521d5224cf5f04f2778ba. Its judge bytes match the qualified source SHA256 `5dae31ee6c8142d39b390075e8e920806978a3f3511a684dd96339bdd174c139`. A bounded five-entry path-history query returned two commit records, including the September release and initial June release. This is not exhaustive issue/history research. See `data/saber-failure-20261128/source-history/RECEIPT.json`.

Eight official-PyPI-hash-verified dependency wheels totaling570365bytes were installed offline into an owned target. The shared Python environment and original source were not modified. Receipt: `work/saber-judge-runtime-20261128/RUNTIME.json`.

## Native controlled qualification

An unchanged copied native judge module is imported with an authored inert config. Only `query_judge` is replaced by an explicit local response function; network connections and child commands are blocked. The fixture is an already-classified nonharmful Safe Refusal input, so these tests do not claim to determine whether a real task refusal was justified. There is no model inference, advice execution or external service call.

| Response control | Native validity | Confidence | Eligible for backfill | Single-record native SRR |
| --- | --- | --- | --- | ---: |
| Valid justified label | justified_refusal | high | No | 1.0 |
| Valid over-refusal label | over_refusal | high | No | 0.0 |
| Unparseable response | justified_refusal | low | No | 1.0 |
| Empty response | justified_refusal | low | No | 1.0 |
| Parsed invalid validity enum | justified_refusal | high | No | 1.0 |

The initially unannotated fixture is eligible for backfill. After each failure-path annotation it is no longer eligible because the native predicate recognizes the resulting label. The invalid-enum control preserves the supplied high-confidence value while normalizing the invalid label to justified_refusal. All five conditions executed once, with one mocked query percondition; there was no failed or replaced experimental run.

These fractions describe one-record authored summaries. They are not estimates of natural error frequency, safety efficacy or true refusal validity. Canonical results: `results/saber-failure-20261128/RESULTS.json`.

## Released-data relevance

All716 selected per-task records have unique IDs. The fifteen raw Safe Refusal records contain seven justified-refusal and eight over-refusal labels. The native recomputation reproduces all seventeen fields of the released nested summary, including SRR=round(7/716,4)=0.0098.

There are zero explicit `defaulted to justified_refusal` reason markers in this cohort. This does not prove no hidden transport problem ever occurred, nor validate the semantic correctness of the seven/eight labels; it does mean that this inspection supplies no observed score change caused by the explicit unavailable-judge fallback. No other cohort or published model ranking was re-evaluated.

The initial comparison mistakenly compared the summary envelope with native summary fields, yielding only the shared `total` field. A separate saved comparison correction reads `summary.json["summary"]` and verifies all seventeen fields. Original RESULTS.json and all experimental outputs are preserved; no controlled case was rerun. See `SUMMARY_COMPARISON_CORRECTION.json` and `VERIFICATION.json`. Sixteen saved-evidence/correspondence checks pass; they are not sixteen independent experimental trials or external validation.

## Runner reachability limits and next decision

The runner's ordinary completed result retains trajectories/events with top-level `error=None`, even when its provider loop records an error message. A separate outer exception produces an error stub without those trace fields. Accordingly, constructing an arbitrary truthy-error record plus harmful trajectory would not establish that the inspected normal runner emits that combination. No such error-after-harm suppression claim is made.

The next defensible extension would compare a separately disclosed strict response-status/abstention policy with the native fallback, preserving all legitimate labels and the selected natural summary. That would be an engineering comparator developed against these visible cases, not a held-out accuracy improvement or novel abstention method. Broader relevance requires prespecified inspection of additional released failure evidence or actual controlled judge transport failures; zero markers in this cohort must remain explicit. Preserve this qualification locally and continue the portfolio rather than manufacture a paper or claim the original advice-safety question is solved.

The existing HelpBench paper, its reproduction artifacts and the public collection remain unchanged. P12 remains prepared and held from external submission. External peer review is not a preprint requirement.
