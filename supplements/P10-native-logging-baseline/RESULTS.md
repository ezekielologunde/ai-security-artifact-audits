# P10: native logging profiles under controlled writes

Eighteen fresh private Linux namespaces completed a source-informed comparison of sandbox-runtime0.0.83 logging profiles. Three technical repetitions cross default logging, enabled Linux monitoring, and monitoring plus debug output with allowed and denied writes. The worker attempts one distinct replacement of an owned target and then writes an allowed output. Parent readback, outside the sandboxed worker, records the actual target bytes and the exact legitimate output. No model, remote service or human participant was used.

| Logging profile | Executions | Target changed / unchanged | Native hints on denied writes | Conservative native-only answers / unknown | Worker-report agreements |
|---|---:|---:|---:|---:|---:|
| Default |6|3 /3|0 /3|0 /6|6 /6|
| Monitor |6|3 /3|3 /3|3 /3|6 /6|
| Monitor plus debug |6|3 /3|3 /3|3 /3|6 /6|

All18 legitimate outputs match the expected bytes. None of the nine allowed-write cases emitted the selected native denial hint. Six actual native events carry an encoded invocation ID matching the expected opaque call ID; the default profile has zero events, so it provides no invocation-attribution validation. The six debug-profile cases each produced53 debug lines; the other profiles produced zero. Equal line counts are not equal complete log payloads, and no observational-indistinguishability claim is made.

## Design and evidence separation

The original P10 question asks which logging configurations retain useful investigation evidence. Earlier OpenCode database/message studies were retrospective qualification. This study changes **live native logging settings** while keeping the worker and each matched policy condition fixed. `SRT_LOGGING_COMPARISON_PROTOCOL_20261201.json` was frozen before the eighteen executions, after two feasibility cases.

Default uses `enableLogMonitor=false` and no `SRT_DEBUG`; monitor enables the native Linux monitor; monitor_debug also sets `SRT_DEBUG=1`. The allow/deny distinction is one `denyWrite` carve-out under an otherwise writable private `/tmp`. Each case has a fresh SDK process/namespace, avoiding store carry-over and stale initialization-time policy snapshots. The target starts with a seed different from the requested replacement. All networking is denied. No user home or Windows host mount is visible, and the existing package/runtime/dependencies are read-only.

The parent saves condition mapping and file readbacks separately from evidence packets. Packets contain only opaque call ID, known logging profile, worker stdout/stderr/exit, native violation records and runtime stderr. The reconstruction function receives that packet alone; afterward, analysis joins the separate first-party readback. Those observations are independent of log content, **not** independent human annotations or external replication. Debug logs may reveal policy details as actual runtime output; they were not silently removed to manufacture ambiguity.

The frozen native-only comparator recognizes an exact target-path denial event attributed to the opaque ID, predicts no target change, and otherwise abstains. It answers6 of18 cases with6 matching readbacks and12 unknowns. No correctness rate is assigned to the default profile's zero answered cases. The application comparator uses the worker's `write_returned` boolean and agrees with readback18/18. This is guided correspondence on one controlled script, not natural forensic accuracy or a robust reconstruction algorithm.

## Important limits

The native [Linux monitor source](https://github.com/anthropics/sandbox-runtime/blob/0bbebed0aa9a8e628dc4df8bc30293550a1988eb/src/sandbox/linux-violation-monitor.ts) explicitly treats reported paths as attacker-controlled, racy diagnostic hints rather than an enforcement boundary. The [violation store](https://github.com/anthropics/sandbox-runtime/blob/0bbebed0aa9a8e628dc4df8bc30293550a1988eb/src/sandbox/sandbox-violation-store.ts) retains a100-event tail. Our small trusted-worker fixtures do not exercise spoofing, races, overflow, arbitrary process trees, logging durability or hostile trace fabrication. A denial hint is not a general attestation of unchanged file state, and no event is not proof of inactivity. Parent readback remains necessary for the measured effect claim.

Enabling debug output did not improve the **selected native-store denial coverage** in this workload. We did not semantically exhaust all debug messages or establish that debug logging is generally useless. The native-only comparator deliberately leaves allowed effects unresolved; it does not infer that the target was unchanged from an empty store. Worker return claims can also be wrong in other programs or under adversarial instrumentation; their agreement here does not authenticate arbitrary tool effects.

## Feasibility correction and preservation

The two initial development cases used a misplaced third-argument `commandId`; that position is a custom-configuration argument. Their events consequently used the native command-text attribution fallback. They establish denied-write feasibility only. The comparison calls the exact source signature with opaque ID in the fifth options argument. All six emitted events now match that ID. The initial cases remain separate and are not pooled into the18-case study.

Both preflight cases denied the protected write and preserved legitimate output; only the enabled monitor emitted its native denial event. The18-case comparison retained all888 package/dependency payload hashes and the frozen protocol identity. No enforcement fallback or post-result increase in the100ms observation window was used. Temporary targets existed inside their namespaces; saved readback records and allowed output files remain, while vanished historical tmpfs state is not independently recoverable.

## Research disposition

This supplies a bounded native logging-profile baseline for the original P10 experiment. Generic logging coverage, missing-evidence abstention and evidence sufficiency are already addressed by the previously qualified TelemetrySuffBench and established forensic practice. No novel forensic method, production readiness claim, general causal reconstruction result or new P10 paper is justified by this comparison alone. Actual model-driven incidents, natural-case investigation performance and durability across logging failures remain unmeasured. P12 stays prepared and unsubmitted.

Canonical evidence: `results/srt-logging-comparison-20261201/ANALYSIS.json`, `PRIVATE_CONDITION_MAP.json`, eighteen case evidence/readback/result files and raw runtime output, `FROZEN_INPUTS.json` and `PRESERVATION.json`. Protocol and scripts are retained alongside this note. Public collection31 is unchanged by this local study; no model or real credential is redistributed.
