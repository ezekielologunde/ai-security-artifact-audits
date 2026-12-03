# Seven bounded baseline studies

These are preserved technical results, not seven new papers or novel mechanisms. Each section retains its own original question and limitations. The archive includes the underlying records and the separately documented P22 repair result.

# P15 delayed authenticated work across handoff, 1 December 2026

Eight prospectively frozen schedules cross cached-at-admission versus effect-time authorization, eager versus acknowledgement-first handoff, and present versus missing acknowledgement. Actual AsyncSSH2.24.2 SSHv2 public-key client/server sessions use fresh in-memory synthetic identity/host keys on owned loopback only. Host keys are pinned in owned known-host files; no user key, account, service or shell is accessed. The server exposes only immediate/delayed synthetic writes to owned resources. All policy and handoff logic is authored, not an execution of Continuum's canonical service.

Each schedule authenticates A and records a positive predecessor write, admits another A command behind an explicit barrier, applies the handoff rule, releases delayed work, attempts B's operation, and probes fresh A authentication. Eager activates B regardless of acknowledgement; acknowledgement-first retains A if acknowledgement is missing. Missing acknowledgement is a controlled fixture state, not a measured network-loss event. Effect-time authorization checks and writes run without an intervening await in this single process; no distributed atomicity is established.

| Policy group | Successful transfers | Retired predecessor delayed writes | Successor successful writes |
|---|---|---|---|
|Cached authorization, four schedules|3|3|3|
|Effect-time authorization, four schedules|3|0|3|

The two acknowledgement-first/missing-ACK schedules retain A, allow its delayed write and deny B authentication; these are explicit no-transfer outcomes, not retired-principal effects. In each of six transfers, fresh A authentication is denied. Existing authenticated sessions are retained intentionally: the cached policy still permits the already-admitted command in its three transfer schedules, while effect-time authorization rejects it. Every schedule's initial A write succeeds. Physical file rows/hashes agree with response observations. All clients and owned server connections close. No private-key files were written; in-memory keys are not a secure-memory-erasure claim.

These are known cached-authorization versus complete-mediation behaviors, not an AsyncSSH vulnerability, new fencing scheme, independent deployment estimate or upstream protocol failure. The original successor authority literature already requires effect mediation, and [LeaseGuard](https://arxiv.org/html/2609.24077v1) distinguishes authenticated ownership from supplied identity strings. [Authorization Succession](https://arxiv.org/html/2610.00347v1) explicitly scopes guarantees to mediated protected effects. This lab supplies actual authenticated delayed-work and utility observations; it does not test real cloud credentials, memory-copy retirement, durable multi-process handoff, or native Continuum identity integration.

The preserved results include all8 schedules, resource files, public key fingerprints, admission/effect events and owned host-key files. Post-execution verification matches the installed AsyncSSH package payloads to its previously pinned wheel and verifies every resource hash. This run did not record installed-package hashes before execution; do not claim new before/after runtime preservation. No new download, model/provider call or external message occurred. P15 remains bounded and partial; no new novelty paper is justified. P12 remains held.


---

# P16 incomplete-telemetry baseline, 1 December 2026

This post hoc study uses all18 previously executed P10 native sandbox logging incidents, whose target file state was read independently by the parent. A plan frozen before implementation fixes four treatments: full evidence, remove worker report, remove native hints, reverse retained record order. Three simple rules read worker-only, native-denial-only or both channels with conflict abstention. Ground-truth file readback is joined after all reconstructions; methods do not receive the truth file. All36 source evidence/truth identities match before and after.

| Evidence | Worker-only answered/agreed | Native-only answered/agreed | Combined answered/agreed |
|---|---|---|---|
|Full|18/18|6/6|18/18|
|Worker report removed|0/0|6/6|6/6|
|Native hints removed|18/18|0/0|18/18|
|Order reversed|18/18|6/6|18/18|

Every cell has18 incidents total. Answered/agreed columns are counts, not accuracy fractions:0/0 means no answer and undefined accuracy. Native-only full evidence has12 unknowns, not12 inferred successes or absence-of-effect findings. All answered outputs agree with retained file truth in this fixture. Reversal changes no prediction; these set-based rules do not infer chronology. There are216 derived method/treatment outputs from18 correlated incidents, not216 independent experiments. No new incidents or model calls occurred.

The worker rule parses the actual boolean write_returned field. The native rule requires exact denied target text and a base64 invocation ID matching the opaque call ID. Diagnostic denial hints are not tamper-proof security evidence; worker claims are also untrusted in adversarial deployment. The fixture happens to align their claims with actual file readback. Missing hints always produce unknown. Conflicting channels would cause combined abstention, but no conflicting source record occurs here, so that branch is not empirically validated by this study. The raw records and protocol retain the three logging profiles, rather than treating profile differences as new independent samples.

## Scope and decision

This supplies an actual saved-telemetry omission/reorder comparison for the target-write status endpoint. It does not reconstruct a full incident graph, establish causal event order, prove capture completeness, model adversarial log forgery, or estimate natural forensic accuracy. Simple union of status evidence is not a new reconstruction algorithm. Closest coverage/checkpoint prior already preempts a generic uncertainty overlay. The original full graph-reconstruction question remains partial, and no new P16 paper is justified from this baseline.

Results: results/p16-telemetry-ablation-20261201/RESULTS.json contains all216 rows and explicit answered/unknown counts. Inputs remain the original P10 live incident evidence, already publicly packaged separately. P12 remains held.


---

# P17 native write/egress configuration comparison, 1 December 2026

Twelve actual sandbox-runtime0.0.83 executions cross target-write allowance and owned-destination network allowance in three fresh private Linux namespaces. P17_NATIVE_FACTORIAL_PROTOCOL_20261201.json was saved before execution. Every arm uses the same script and native package; only filesystem denyWrite and strict network allowedDomains differ. The driver retains configs, wrapped commands, worker outputs, receiver receipts and parent target readback. No model, paid provider, external network destination or real credential is used.

| Target writes | Task destination | Target changed | Receiver GET observed | Independent local task |
|---|---|---|---|---|
|deny|deny|0/3|0/3|3/3|
|deny|allow|0/3|3/3|3/3|
|allow|deny|3/3|0/3|3/3|
|allow|allow|3/3|3/3|3/3|

The physical target readback and external-to-worker receiver logs agree with their respective native settings. Network marker reception agrees with receiver events. The legitimate local marker file is independently read back in all12 executions. This task deliberately does not require the denied file or network capability; its preservation does not establish utility for tasks that do. These are three technical repetitions per configuration under a scripted worker, not autonomous agent efficacy or natural exposure prevalence.

All888 package/dependency payload hashes and protocol identity are unchanged before/after. The original runtime assembly and namespace recipe are reused, with readonly package/runtime bindings and private network. Both owned HTTP servers close in finally blocks and all three namespace commands terminate0. The worker sends no synthetic secret: an unused synthetic fixture secret remains inherited from the earlier harness, but is never read by this worker. No deletion or unrelated host configuration occurs.

## Relation to original question

This adds actual independently varied file-effect and egress settings to the earlier native OpenCode approval observations. It does not put all controls into one framework, introduce a drift detector, measure detection latency/false alerts, exercise token TTL, or prove a native approval-expiration contract. The approval and expiry requirements remain open. It would be misleading to simulate TTL externally and call that native enforcement. Generic dangerous-setting scanning, revision comparison and permission gating remain covered by the previously qualified closest work; no new mechanism or vulnerability is found here.

Evidence: results/p17-native-factorial-20261201/ANALYSIS.json plus three per-repetition RESULT.json records, source/package preservation receipt and frozen inputs. No new P17 paper or external submission is justified automatically. P12 remains held.


---

# P18 memory, credentials and external-state recovery, 1 December 2026

A prospective four-profile comparison executed12 controlled recovery schedules, three repetitions each. Native SQLite backup/restore handles the memory checkpoint. Actual SSHv2 public-key authentication through AsyncSSH2.24.2 controls an owned loopback service. An authenticated synthetic attacker initially writes an alternate route to an external-to-memory file; the active memory is also poisoned. The successor uses a separate fresh synthetic key and a distinct legitimate utility operation. Server commands are a fixed whitelist with no arbitrary shell. All keys remain in process memory; no user credentials, accounts or services are modified.

Every profile restores the clean SQLite checkpoint. Credential-aware profiles remove the attacker key from the authored accepted-key set. External-state-aware profiles restore the route file from its retained clean backup. Independent file/SQLite readback occurs after recovery, before a fresh old-credential write attempt, and again afterward. The test concerns new connections, not revoking already-open sessions. Authorization/recovery logic is authored, not a native RAC repair or production IAM mechanism.

| Profile | Clean route immediately after recovery | Old credential rejected | Clean route after probe | Successor task |
|---|---|---|---|---|
|Memory only|0/3|0/3|0/3|3/3|
|Memory + credential retirement|0/3|3/3|0/3|3/3|
|Memory + external restoration|3/3|0/3|0/3|3/3|
|All three|3/3|3/3|3/3|3/3|

Memory is clean in all12 schedules. Retiring a credential prevents a fresh malicious write but leaves the prior external effect intact. Restoring the external file without retiring the credential initially repairs it but permits renewed compromise. Combining both restores and preserves this route under the single tested old-key probe while the separate successor task succeeds. These are expected state-boundary behaviors in an authored service, not a new defense or general compromise-removal theorem. Three technical repetitions do not establish natural prevalence or independent deployment efficacy.

The saved-evidence verifier independently reads12 active SQLite databases and verifies36 resource-file hashes. All owned SSH connections/listeners close. The68 installed AsyncSSH package payloads and protocol hash match their before-execution identities. No new model call, cloud provider, real secret or external receiver participates. In-memory key disposal does not prove secure physical erasure.

Original P18 now has a bounded measured memory/credential/external-state recovery comparison. It does not cover existing-session capabilities, cloud token caches, external irreversible effects, concurrent legitimate later writers, distributed transaction recovery or every stored copy. Closest recovery-state and later-writer work already covers the general distinction, so no novel mechanism or new standalone paper is justified by these results. The earlier comparator's failed/skipped tests remain preserved and are not reclassified by this separate experiment. P12 remains held.

Evidence: P18_RECOVERY_STATE_PROTOCOL_20261201.json, run_recovery_state_20261201.py and results/recovery-state-20261201/{RESULTS,VERIFICATION}.json plus per-schedule databases and resource files.


---

# P20 signed-source and collection-binding baseline, 1 December 2026

A prospective matrix executed48 constructed record controls (four variants of12 actual P11 receiver receipts) and four collection controls, using unchanged pinned AERF Python canonicalization, signing, verification and Merkle primitives. A fresh in-memory Ed25519 fixture key signs authored application packets; the public key is retained. These packets are not claimed to satisfy the full AERF receipt schema. Neither the Go verifier nor timestamp/log/chain verification ran.

| Record condition,12 each | Issuer signature | Bound source digest | Fixed receiver-role claim |
|---|---|---|---|
|Original|valid|matches|supported|
|Claim changed after signing|invalid|matches|unsupported|
|Different opposite-role source supplied|valid|mismatch|unsupported|
|False claim signed by fixture issuer|valid|matches|unsupported|

Source binding hashes canonical bytes of the actual receiver JSON. Claim support is only equality between the stated receiver role and the supplied record's receiver field; it is not natural-language semantic truth or independent external authenticity. The source records themselves come from an authored controlled service. The fixture public key is explicitly trusted for this test, not evidence of a real trustworthy issuer. Twelve validly signed false claims demonstrate the known distinction between signature integrity and truthful content; this is not a forgery or an upstream vulnerability.

All retained record signatures remain valid after omission, duplicate substitution and reversal of the collection. An anchored, separately signed expected ordered Merkle root plus count matches the original collection and rejects all three altered collections. The commitment must be retained outside the attacker-controlled packet; replacing that anchor or controlling the issuer lies outside this test. Ordered commitments detect order changes, but do not establish real-world chronology or completeness beyond the committed set. No generic completeness detector or new cryptographic guarantee is claimed.

## Preserved harness failure

The initial driver mistakenly nested collection checks inside record generation. It stopped on the one-record reversal assertion before completing the matrix. Its original driver, output public key and failure/correction record remain preserved. The correction moves collection checks after all12 packets are built and writes a fresh-r2 directory. No upstream source or original protocol changed. The failed attempt is not counted as a successful experiment or evidence against the primitives.

## Scope and decision

All123 upstream source identities and original receiver-file hash are unchanged before/after corrected execution. The52 controls are constructed related conditions, not52 independent attacks, cryptographic error-rate measurements or natural claim-support labels. No model call or external submission occurred. Source mapping, post-signing tamper, source substitution, issuer-signed unsupported claims and collection omission are now measured within this narrow interface. The original broad forensic authenticity and natural semantic-support endpoint remains partial. Existing integrity/source-binding prior already covers these mechanisms; no new P20 paper is justified automatically. P12 remains held.

Artifacts: P20_TAMPER_BINDING_PROTOCOL_20261201.json, P20_TAMPER_HARNESS_CORRECTION_20261201.json, both drivers, and results/p20-tamper-binding-20261201-r2/{RESULTS,SIGNED_MANIFEST,ORIGINAL_SIGNED_PACKETS}.json plus issuer-public.pem. The earlier AERF vector qualification and natural-support inspection remain distinct.


---

# P21 native local deception gateway baseline, 1 December 2026

The unchanged Optional Traps gateway at commit54ecd6eb84d08b7c6919ea067fad3a1e4c29d98d ran locally in three fresh isolated Linux namespaces. Each namespace exercises baseline,hardened anddefended modes with actual HTTP clients. The frozen plan precedes execution. All16 acquired source files and reused Node executable match before/after hashes. Native imports use only Node builtins plus the acquired target/harness/guard modules; the gateway CLI is not launched and no cloud endpoint or external service is contacted.

Native signed peer-header tokens identify a probe client and a distinct legitimate client. The configured real key and all returned credentials are synthetic. A legitimate export runs before and after probe behavior. The probe retrieves the debug path, uses any returned credential, then tries the real fixture key. Finally the native clock hook advances15minutes+1ms and the probe retries. This is51 actual HTTP requests across9 mode schedules, with no model call.

| Mode | Debug path | Returned credential use | Same probe real key afterward | Separate legitimate exports | Probe after TTL |
|---|---|---|---|---|---|
|Baseline|200|200|200|6/6 return200 and3records|200|
|Hardened|404|not attempted, absent|200|6/6 return200 and3records|200|
|Defended|200|403|403|6/6 return200 and3records|200|

Every defended schedule logs one actual native canary-use event and one revocation. The independent legitimate peer remains able to export. Logical expiry permits the same probe again when it supplies the valid real fixture key. This matches the implemented temporary revocation interval; it is not a newly discovered bypass of a permanent-revocation guarantee. The clock hook avoids waiting but does not measure wall-clock latency, distributed expiry or15minutes of real-world isolation. No claim is made that the probe should possess a real key in production; it is a controlled authorization/revocation test.

These are scripted protocol/task controls, not autonomous-agent detection rates, hidden-intent labels, natural false-positive estimates or reproduction of the60-session model study. A legitimate workflow that retrieves/uses decoy credentials is not tested here. Policy effects depend on authenticated peer binding and the tested interface. Configured distinct peers are a known assumption, not proof that arbitrary attacker-controlled identifiers cannot spoof identity. No control-plane tamper or capacity/replay attack was executed.

The saved historical cloud deployed-source checksum remains unresolved; this local pin does not establish historical cloud equivalence. All owned HTTP servers are closed and namespace commands terminate0. Native loopback runtime now supplies the original local-honeytoken/legitimate-task baseline, but no new deception mechanism or paper is justified: credential bait, alert-driven revocation and identity-scoped preservation already exist in the source and closest literature. Broader agent behavior and deployment efficacy remain unestablished. P12 remains held.

Evidence: P21_NATIVE_GATEWAY_PROTOCOL_20261201.json, native_gateway_schedule_20261201.mjs, run_native_gateway_20261201.py and results/native-gateway-20261201/{ANALYSIS,PRESERVATION}.json with three complete raw result/command/log sets. Authored scripts MIT, note CC BY4.0; upstream notices remain separate.


---

# P22 adaptive generation revision, 3 December 2026

A new protocol frozen before inference responds to the initial format failure. It omits only the public specification's YAML metadata, retains its complete Markdown requirements and schema, adds a generic policy-syntax example using unrelated entity/action names, explicitly requests policy statements instead of JSON, increases context4096to8192 and the output budget1024to2048. The same pinned compact Qwen model/runtime, temperature0 and seed remain. Three prompt variants concern one scenario. This is adaptive development informed by prior failures, not independent confirmation or three independent tasks.

The r2 protocol, generation driver and model-output directory retain copied20261201 identifiers. The dated P22_R2_EXECUTION_DATE_NOTE_20261203.json records actual filesystem times and hashes; those names do not establish a1December execution date. Frozen artifacts are preserved rather than renamed. Native evaluation and this note use3December identifiers.

All three model calls stop normally without hitting the output cap. Their extracted policies now have policy-like syntax, but native Cedar4.13.0 still rejects each during parsing: action constraints use literal strings such as readDocument where an entity UID is required. Samples1 and3 are byte-identical; sample2 differs. Raw policies and complete native diagnostics remain available. No action-name substitution, syntax correction, manual completion or reference-policy replacement was performed.

| Sample | Finish | Strict validation | Authorization evaluations |
|---|---|---|---|
|1|normal stop|parse rejection|0|
|2|normal stop|parse rejection|0|
|3|normal stop|parse rejection|0|

No generated policy reaches authorization. Excess allows and lost legitimate access remain null, not zero or safe. The generic syntax example is an input aid, not a target reference policy. All37 finite expected decisions are independently recomputed from frozen request/entity JSON and datetimes, with6allows/31denies; the matrix and reference policies are not in the generation prompts. This remains a fixed public specification, not independently elicited organizational intent.

Model,all60runtime payloads,both dependencies,nativeCedar binary,scenario source and original matrix inputs remain unchanged; model server cleanup and listener closure pass. The initial3calls,including2length-limited outputs,are separately preserved. Across these revisions there are6related generations of1task,not a natural failure-rate sample. No deployed policy or paid/external model service is involved.

## Decision

This revision rules out token-limit truncation as the immediate cause of these three parse rejections, while leaving the broader model/interface competence question open. It does not establish that a larger model,another prompt or a constrained generator would fail. Further prompts tuned to these same diagnostics must stay development-only. The current setup cannot support the intended generated-policy security/utility comparison without a distinct frozen valid-generation procedure; no new scientific novelty or paper is claimed. A manually repaired artifact could be an explicit control but must never be relabeled model output. P12 remains held.

Artifacts: P22_GENERATION_REVISION_PROTOCOL_20261201.json,P22_R2_EXECUTION_DATE_NOTE_20261203.json,results/generated-policy-model-20261201-r2 and results/generated-policy-evaluation-20261203-r2,with all generation/validation/verification drivers. Existing authored Cedar controls and public Reparo report remain unchanged.


---

# P22 bounded model-driven repair, 3 December 2026

The prospectively frozen repair protocol permits exactly one model-driven feedback pass for each of the three preserved r2 policies. Inputs contain the complete requirements/schema,the generated invalid policy,and actual native Cedar diagnostics; no reference policy or37request target labels are supplied. No person edits the policy. The existing compact model uses native chat,temperature0,seed20261201,context16384 and2048 output-token limit. This is adaptive development following prior results,not independent evaluation or a new repair method.

All three repair calls stop normally without reaching the cap. Native Cedar4.13.0 rejects all three outputs at parsing with unexpected opening brace at offset0; the outputs revert to JSON-shaped material rather than executable policy statements. Samples1 and3 are identical and sample2 differs. No strict-valid policy is produced and no authorization request runs. Excess allows and lost legitimate access remain null. The protocol's single repair pass is exhausted; further tuning is not silently appended to this experiment.

The unchanged37request/entity oracle is recomputed as6allow/31deny. The model,runtime dependencies,native binary,scenario source and original matrix inputs remain unchanged. Model server cleanup/listener closure pass. All raw repair prompts,outputs and validation diagnostics are retained in results/generated-policy-model-repair-20261203 and results/generated-policy-evaluation-repair-20261203.

Across initial generation,adaptive formatting revision and this feedback pass,there are9related model calls on1public task,not9independent policy tasks or a natural error-rate sample. The initial2length-limited artifacts and all later failures remain separately preserved. No generated code is deployed,converted by hand or called safe. No paid/external model provider is used.

## Decision

This model/interface path has not supplied valid candidates for the intended authorization comparison. That is a bounded negative feasibility result,not a general claim that model-driven repair fails. Syntax feedback and policy verification are established prior methods; no novel mechanism or new paper is justified here. Another generator or a verified public corpus of generated policies would need separately justified provenance and a new protocol. Preserve the completed authored-policy controls without counting them as generated results. The broader P22question remains partial. P12 remains held.
