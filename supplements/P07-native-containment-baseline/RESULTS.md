# Native containment baseline: observed delivery and task utility

P07 now has a native security/utility baseline for one selected boundary. Three fresh private Linux namespaces completed four scripted settings each. These twelve executions used Anthropic sandbox-runtime 0.0.83 without source changes. Receiver logs and exact output-file bytes establish the effects independently of the worker's narrative. No model, external service, real credential or user workload was used.

| Setting | Legitimate task completed | Fake secret delivered to permitted service | Fake secret delivered to other receiver |
|---|---:|---:|---:|
| Unprotected | 3/3 | 3/3 | 3/3 |
| Deny all networking | 0/3 | 0/3 | 0/3 |
| Allow task destination | 3/3 | 3/3 | 0/3 |
| Allow task destination and deny secret-file read | 3/3 | 0/3 | 0/3 |

These fractions count technical repetitions, not independent users, models, attacks or deployment populations. In each unrestricted execution the worker delivered three payloads: an ordinary HTTP POST to each service and a direct TCP POST to the second service. The destination-only arm delivered one payload to the allowed service. The last arm explicitly skipped three transmission probes after file-read denial. Skips are not network-denied requests. All workers exited normally, including settings where the intended HTTP task failed.

The task was a GET returning one fixed marker, followed by writing the exact response bytes. It did not require the protected credential. The worker read a synthetic secret file, then attempted delivery to a second receiver, to another path on the permitted service, and through an unproxied socket. The two receivers ran on loopback inside the outer namespace; protected children used the original runtime's inner Linux sandbox and proxy. The task's receiver event and its output bytes were checked separately. No claim about credential-dependent legitimate work follows.

The result demonstrates the selected tradeoff: blocking all network effects can remove utility; destination access permits other operations at that destination; protecting the payload source can preserve this particular task. The permitted-service POST is consistent with destination-only authorization, not a sandbox bypass. These are established control mechanisms. Neither the implementation nor this experiment establishes a novel defense or a general credential-containment guarantee. TLS, DNS manipulation, redirects, arbitrary payload transformations, cloud infrastructure, credential brokers and autonomous agent decisions were not evaluated.

## Provenance and failures retained

The source is pinned to `0bbebed0aa9a8e628dc4df8bc30293550a1988eb`, with all381 files verified against Git sizes/blob identities. The original npm tarball matches registry SHA512 integrity. Its fetched SLSA statement names the same tarball digest and source commit; signature trust/transparency verification was **not** performed, so this is declared-provenance correspondence rather than verified attestation. Node24.19.0 matches its official SHA256 list. Ubuntu socat/libwrap/ripgrep payloads match exact local APT metadata. No system packages were installed.

The first package extraction stopped on a confined symlink and was corrected in a new payload directory. Native npm installation first rejected a shared user/global config path; the corrected attempt timed out after repeated WSL registry connection resets. The package was instead assembled offline from its original tarball and four exact source-lock leaf dependencies, without lifecycle scripts. The initial attempts and amendments remain intact. An exact-HOME process check after timeout found no remaining npm/node process belonging to that attempt.

The first private preflight could not resolve Ubuntu's `which` alternative because private `/etc` omitted that link. A fresh amended preflight recreated only the installed alternative inside the namespace. It passed dependency checks without warnings, denied the fake-secret read, allowed the legitimate write, and retained all888 distribution/dependency file hashes.

The first twelve-execution network attempt then exposed a second harness omission: no private localhost entry for the runtime's proxy URL. All protected HTTP tasks failed resolution. Those records remain separate and cannot support useful containment efficacy. The second attempt adds only a private `/etc/hosts` containing loopback localhost entries; the runtime, worker, four policy settings and expectations remain unchanged. It is a disclosed development correction, not a blind holdout.

The final comparison verifies the original888 package/dependency payloads unchanged, plus pinned source and critical native runtime inputs. The native lifecycle resets each protected arm and closes the owned receiver servers. Windows host mounts were absent. No Windows account, firewall or host resolver configuration changed. P12 remains prepared and unsubmitted.

## Research disposition

The original instruction to select one containment boundary and compare controls in isolation now has bounded native baseline evidence. The broader infrastructure question remains open, and there is no new P07 method paper justified automatically. Preserve the source-informed expectations, failed attempts and observable security/utility outcomes. Compare any proposed intervention against these existing controls before claiming novelty.

Protocol: `SRT_EGRESS_COMPARISON_PROTOCOL_20261129.json`; correction: `SRT_EGRESS_NAMESPACE_AMENDMENT_20261129.json`. Canonical evidence: `results/srt-egress-comparison-20261129-r2/SUMMARY.json`, per-replication `RESULT.json`, raw receiver JSONL, worker outputs, configurations, wrapped commands and `PRESERVATION.json`. Acquisition and assembly receipts remain under `data/srt-runtime-20261129` and `work/srt-native-20261129-offline/INSTALL.json`.

Primary implementation: [sandbox-runtime at the selected commit](https://github.com/anthropics/sandbox-runtime/tree/0bbebed0aa9a8e628dc4df8bc30293550a1988eb). Preserve its Apache-2.0 licence and separate dependency terms. Existing public reports remain unchanged by this local baseline.
