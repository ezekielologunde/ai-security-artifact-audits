# P23 derived-summary/cache revocation baseline, 3 December 2026

A prospective four-profile experiment combines the pinned native Lightfoot source index with separate authored SQLite summary/answer caches. The existing local model actually generates two summaries and two cached answers from two owned source facts; all outputs retain their literal route-code markers. Model source content is synthetic. The Lightfoot retrieval embedder is an explicit deterministic4D stand-in through its supported parameter; native indexing,deletion,context construction and SQL/vector storage run unchanged. No learned-retrieval accuracy or upstream answer-generation reproduction is claimed.

The two application cache rows per source carry an explicit source ID. Profiles use native document deletion alone,coordinated deletion of the two owned cache rows,restoration from retained pre-revocation closed-store snapshots,and that restoration plus an external retirement gate. Snapshots are copied to fresh paths; originals are never overwritten or deleted. The gate checks a retirement set outside restorable stores before source-ID lookup; it is authored policy,not a native Lightfoot feature or a new mechanism.

| Profile | Retired marker in native context | Retired summary/answer served | Retired cached data still physically present | Surviving cached answer retained |
|---|---|---|---|---|
|Native deletion only|no|yes/yes|yes|yes|
|Cascade owned caches|no|no/no|no in active cache|yes|
|Cascade then stale restore|yes|yes/yes|yes|yes|
|Restore plus external retirement gate|native query skipped|no/no|yes|yes|

The raw index and caches are separate application surfaces. Leaving external caches untouched is not a violation of a native document-deletion guarantee. In the gated profile,physical copies and snapshots still retain the retired marker; query refusal is not physical erasure or model-weight forgetting. The gate depends on trusted source-ID mediation and protected retirement state; alternate callers,unmediated file access,shared/multi-source summaries and stale retirement authority are outside this test. No claim of RAG-ecosystem-wide removal follows.

Four independent read-only native-index queries and four read-only cache-database inspections corroborate physical rows. All four snapshot input sets remain byte-identical; their retained content is an explicit limitation. The27 acquired upstream source files match pinned hashes before/after. The four model calls preserve model/all60 runtime payloads/both dependencies and close the server/listener. Profiles are related controlled conditions on two sources,not four independent privacy attacks or a natural failure rate.

The first native attempt used the shared Python environment and stopped at import because SciPy was missing,before the experiment directory existed. The unchanged driver then ran in the previously qualified Lightfoot environment; the runtime note and execution stderr/stdout preserve that boundary. No new dependency or weight download,paid provider or external service was used.

## Research decision

This adds actual model-derived summaries and cached answers to the original source/index revocation endpoint. Known cascades,restorable state and external authority placement are prior art and already overlap the P12 methodology; this is an applied native-index baseline,not a new paper or upstream vulnerability. The original broad question remains partial for arbitrary consumers,shared derivations,concurrent updates and unmediated copies. Existing Lightfoot/RAGtrap reports and their distinct storage findings remain unchanged. P12 remains held.

Artifacts: P23_DERIVED_CACHE_PROTOCOL_20261203.json,P23_DERIVED_CACHE_RUNTIME_NOTE_20261203.json,generation/native drivers,results/derived-cache-model-20261203 and results/derived-cache-cascade-20261203/{RESULTS,VERIFICATION}.json plus actual owned databases/snapshots. Literal marker retention is a narrow output metric,not independent semantic assurance.
