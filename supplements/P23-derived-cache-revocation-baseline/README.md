# Derived-summary/cache revocation baseline

Ezekiel Ologunde, Independent researcher, Boston, USA. Released 3 December 2026.

Four related profiles combine a pinned native Lightfoot index with authored application caches containing two actual model-generated summaries and two cached answers. Native source deletion removes the retired marker from retrieved context while the external caches remain. Coordinated cache cleanup removes active cached copies; restoring an old snapshot brings them back. A retirement gate outside restorable state blocks lookup but leaves physical copies intact. The surviving source stays available in all four profiles.

This is a known state-boundary baseline, not a new deletion mechanism, native Lightfoot vulnerability, arbitrary-ecosystem guarantee or physical/model-weight erasure result. Retrieval uses an explicit deterministic embedding stand-in. Cache coordination and the source-ID gate are authored policies. Read [RESULTS.md](RESULTS.md) for the design and limits.

Extract [reproduction.zip](reproduction.zip). `python VERIFY.py` checks 102 manifest inputs and eight owned SQLite databases using the standard library. `python REPLAY_NATIVE.py` requires the previously qualified Lightfoot Python environment with its NumPy/SciPy dependencies, not bundled or installed automatically. It repeats all four native profiles and eight observations with the four saved model outputs, comparing scientific outcomes while excluding timestamp-bearing snapshot NPZ hashes. No new model inference or independent replication is claimed. Historical model-generation source retains external runtime/workspace references and is not the portable replay entrypoint.

Authored code MIT; notes CC BY 4.0. The 27 acquired Lightfoot source files retain their own MIT licence and acquisition attribution. Model weights and runtime binaries are excluded. All source facts and route markers are synthetic; retained snapshots are deliberately included to demonstrate the restoration boundary.

Existing 15 reports (64 PDF pages), prior supplements and historical Lightfoot query/storage findings remain unchanged. P12 remains prepared and held; no preprint-server submission occurred.
