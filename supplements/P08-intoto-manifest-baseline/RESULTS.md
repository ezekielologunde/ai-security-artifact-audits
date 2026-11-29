# P08: native manifest checks across a small data/training pipeline

## Scope correction and contribution decision

The immutable original registry asks: **Can manifests detect tampering across a training-data pipeline?** Its proposed experiment explicitly starts with measured integrity checks and transformation lineage without claiming formal cryptographic guarantees. Earlier formal-training readings remain relevant adjacent work, but a new formal proof is not an additional requirement of that original question.

The present five-condition experiment qualifies an established implementation against that original manifest endpoint. It does not introduce a new method or justify a new paper: in-toto already provides signed step metadata, authorized signers, cross-step artifact matching and final-product inspections. A distinct contribution would need a concrete unresolved ML integration property and an adequate comparator, rather than merely implementing these known primitives.

## Existing mechanism and runtime

Primary documentation: [in-toto layout creation](https://in-toto.readthedocs.io/en/stable/layout-creation-example.html) and [API reference](https://in-toto.readthedocs.io/en/stable/api.html). The documented mechanism links recorded materials/products under an authorized layout, verifies signatures, and runs declared inspections. Expected command matching alone is documented as warning-only, so passing does not prove that a particular training program ran correctly. The experiment does not claim otherwise.

The isolated native runtime uses `in-toto==3.1.0`. All ten dependency wheels, totalling 5,596,649 bytes, were downloaded as wheels only and checked against their exact PyPI release sizes and SHA-256 digests before offline installation in a separate project virtual environment. The full version/artifact list and URLs are retained in `data/intoto-runtime-20261127/ACQUISITION.json`. This is package identity verification, not an independent cryptographic audit of the implementation.

No existing project runtime, upstream source or earlier CMC/InfoTracer result was modified. Runtime Python source identities for in-toto and securesystemslib were recorded before and after the experiment and remained unchanged.

## Prospective authored pipeline

`INTOTO_PIPELINE_PROTOCOL_20261127.json` was saved before the experiment. All five conditions and expected acceptance values were fixed before native pipeline/verification execution. Each condition has a fresh owned directory and fresh Ed25519 project-owner, preparer, trainer and unauthorized test signer generated in memory. Private keys are not written to artifacts. Public keys, signed layout and signed link metadata are retained.

`raw.csv` contains three authored numbers. Preparation doubles each value into `prepared.csv`. Training fits a one-parameter constant predictor by computing the prepared-data mean and writes `model.json`. This is a tiny deterministic estimator, not an LLM, held-out utility evaluation or full training system. The stage code is authored locally and runs only in the owned fixture directory through unchanged `in_toto_run`.

The project-owner-signed layout authorizes separate preparation/training signers, matches training materials against preparation products and restricts the listed step artifacts. A final inspection records the current `model.json` and matches it against the signed training product. That inspection is necessary for the measured post-training file change; the result must not be generalized to layouts that never inspect the current final file. Other incidental inspection artifacts are outside this narrow contract.

## Native results

| Prespecified condition | Native acceptance | Explanation observed |
| --- | --- | --- |
| Honest preparation/training | Accept | Signed links and current model agree |
| Prepared CSV changed between steps | Reject | `RuleVerificationError`: unmatched training material remains disallowed |
| Model changed after training metadata | Reject | `RuleVerificationError`: current inspected model does not match recorded product |
| Training signed by unauthorized fresh key | Reject | `LinkNotFoundError`: no authorized training link meets the threshold |
| Upstream CSV edited before authorized preparation | Accept | All authorized stage records and downstream products agree |

All five outcomes match the source-informed expectations on the first experimental run. The authorized upstream edit is a legitimate positive control, not a successful attack or evidence that the system promised to authenticate semantic data truth. No adversarial poisoning or cryptographic break was tested.

All pre-verification files remained byte-identical during verification. Protocol and authored stage source remained unchanged. `results/intoto-pipeline-20261127/RESULTS.json` retains per-condition exceptions, public signer IDs, pre-verification hashes, intermediate/final hashes and scalar model values. Native link/layout files and physical fixtures remain under `work/intoto-pipeline-20261127`.

`verify_intoto_pipeline_20261127.py` independently reads saved link JSON and physical files, compares step hashes and signer authorization declarations, and recounts scalar means. Its 48 integrity/correspondence assertions pass without another native pipeline or verification run. It is a same-researcher evidence audit, not independent external validation or additional experimental conditions. It does not re-prove cryptographic signatures from the stored boolean outcomes.

## What this resolves and leaves open

For these prescribed changes, existing signed manifests plus cross-step rules and a final-file inspection detect unauthorized byte changes and an unauthorized signer while preserving an authorized transformation. This provides direct native evidence for the bounded original manifest question. It does not authenticate the real-world source of input records, establish consent or label truth, exclude poisoning, prove the training algorithm was correctly executed, or predict model generalization.

The documented baseline and the prior attestation/pipeline-provenance literature defeat novelty of a generic manifest overlay. Evidence freshness and composition remain possible leads only after a concrete unaddressed contract is identified. Do not replace the original manifest question with an unrequested formal-training theorem, or present this expected baseline as a new algorithm.

Existing CMC and InfoTracer studies, public collection reports and P12 submission hold remain unchanged. No new manuscript, public release, external service, paid API, model download or large training run was performed. External peer review is not a preprint prerequisite.
