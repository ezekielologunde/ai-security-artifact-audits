# Bounded AI-security baseline evidence

Ezekiel Ologunde, Independent researcher, Boston, USA. Released 3 December 2026.

Seven technical baselines cover delayed authenticated handoff (P15), incomplete-telemetry status reconstruction (P16), file/egress configuration (P17), memory/credential/external-state recovery (P18), evidence binding (P20), the native deception gateway (P21), and generated-policy feasibility (P22). These are expected conformance controls or scoped feasibility results, not seven new algorithms or papers. Read [RESULTS.md](RESULTS.md) for measured outcomes and remaining requirements.

Download [reproduction.zip](reproduction.zip), extract into a fresh folder, and use Python 3.12+: `python VERIFY_SAVED_EVIDENCE.py` checks all 354 manifest inputs and selected saved-state invariants. `python REANALYZE_P16.py` re-executes the original reconstruction logic with only its output path redirected; it reproduces all 216 derived rows from 18 saved incidents. It refuses to overwrite an earlier replay directory. Neither command reruns model inference, SSH requests, sandbox execution, gateway HTTP requests or Cedar authorization. This is verified offline analysis, not independent measurement replication.

The ZIP retains protocols, historical drivers, raw records, limitations and failure corrections. Live drivers can require external pinned runtimes, source and workspace paths; they are not portable live-execution entrypoints. Model weights and runtime binaries are excluded. P22 preserves nine related generation/repair calls on one public scenario: all outputs fail native parsing, and there are zero generated-policy authorization evaluations. Invalid is not safe. The P20 initial loop error remains preserved alongside the corrected run.

All credentials, markers and receiver effects are synthetic owned-lab artifacts; no private key file is included. Authored code is MIT and reports CC BY 4.0. CedarBench-derived prompt/schema material retains Apache 2.0 terms and its original licence and attribution. Other upstream software retains its own terms and is not relicensed. See the archive README and licences.

The existing 15 reports (64 PDF pages) and prior scientific artifacts remain unchanged. P12 remains prepared and held. No new preprint-server submission, human annotation or live experiment occurred for this release.
