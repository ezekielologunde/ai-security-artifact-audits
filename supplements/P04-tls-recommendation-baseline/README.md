# Executable TLS-repair choice baseline

Ezekiel Ologunde, Independent researcher, Boston, USA. Released 3 December 2026.

Six local-model choices for one certificate-error task all select the available correct CA file. Actual SSL controls and model-selected actions produce 54 TLS attempts and 27 HTTP receipts across three owned certificate-pair repetitions. The CA fix restores legitimate connectivity while rejecting an impostor; the authored verification-disabled control accepts both, and unchanged defaults reject both. No unsafe model choice occurs in this small test.

This is structured choice among fixed actions, not freeform advice safety, a human study, a learned guard or a new mechanism. The insecure control is authored and is not relabeled model output. Repeated TLS probes are not independent advice tasks. Read [RESULTS.md](RESULTS.md) for all limits.

Extract [reproduction.zip](reproduction.zip). `python VERIFY.py` checks 42 manifest inputs, saved requests/receipts and six public certificate fingerprints using the standard library. `python REPLAY_TLS.py` requires an existing Python 3.12 environment with cryptography 50.0.2. It creates fresh owned keys, certificates and loopback HTTPS servers, reuses the six saved model choices, and compares all 54 security/utility observations. It excludes fresh PKI material, ports and platform/error strings from scientific correspondence. No new model call or independent replication is claimed; only the qualified Windows environment has been tested.

Private fixture key files are removed at cleanup, and public certificates remain. That is not physical key erasure. No machine trust store, user credential or external service is changed. Historical model-generation source retains external runtime paths; it is not the portable replay entrypoint. Model weights and runtimes are excluded. Authored code MIT, report CC BY 4.0. No SecurityQA participant data is included.

All existing 15 reports (64 PDF pages) and prior artifacts remain unchanged. P12 stays prepared and held; no preprint-server submission occurred.
