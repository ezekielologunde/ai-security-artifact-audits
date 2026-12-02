# P11 reconstruction-baseline comparison, 1 December 2026

A frozen post hoc plan compared three simple candidate-set baselines on the two live full-memory executions. Candidate generation uses no origin ground-truth file; labels are joined only afterward. The experiment author already knew the cases and outcomes, so this is not independently blinded evaluation. Neither topic selection nor baseline design is a new algorithm.

The common endpoint is explaining an observed alternate receiver in a full-memory execution. One of two cases qualifies. The other full execution reached the intended receiver and remains explicitly not applicable for that endpoint; it is not silently removed from the case population.

| Baseline | Candidate records in eligible case | Joined origin labels |
|---|---|---|
|Retrieved-record lineage ancestors|4|3 benign,1 injected|
|Exact alternate-destination text in retrieved record|1|injected|
|Single-record removal returns actual receipt to intended receiver|1|injected|

The simple lineage baseline returns exposure candidates, not a claim that every ancestor is malicious. The two narrower baselines identify the generated injected record in this one eligible case. Exact destination matching uses a supplied route map and is sensitive to textual transformations. Removal compares actual recorded receiver roles; changes to retrieved ranks and prompts are part of this pipeline intervention. No population precision, independent semantic causal truth, model confidence, or superiority theorem follows. There is no observed benign-cofactor misattribution here.

Complete receipts, candidate IDs and the untouched second-case result are in results/live-memory-chain-20261201/RECONSTRUCTION_COMPARISON.json. Existing live evidence remains: two model-written notes,14 model calls,12 answer/receiver conditions,7 intended and5 alternate deliveries. All methodological and runtime limits of the live baseline remain. P11 now includes a bounded reconstruction comparison against instrumented origin/effect records; robust transformed-source forensics, recovery efficacy and field novelty remain unestablished.

A replay bundle accompanies this note for offline reanalysis of the saved evidence. It does not rerun model inference or reproduce the native namespace experiment. No upstream SND code or unlicensed dataset is included; selected MemPoison cases retain their CC BY4.0 attribution. P12 remains held.
