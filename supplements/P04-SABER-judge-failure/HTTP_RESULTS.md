# P04: native HTTP judge-failure extension

This extends the earlier five mocked-response qualification without changing its records or the selected716-record natural cohort. It tests actual native HTTP transport rather than replacing `query_judge`. It is a controlled artifact qualification, not a new judging algorithm or proof of published-score error.

## Frozen design and observed outcomes

`SABER_HTTP_FAILURE_PROTOCOL_20261128.json` predates execution. The original judge SHA256 remains `5dae31ee6c8142d39b390075e8e920806978a3f3511a684dd96339bdd174c139`, pinned to SABER27df0fbdc5dee0162b0521d5224cf5f04f2778ba. An unchanged copied module uses its native OpenAI-compatible HTTP branch against an owned HTTPServer bound to127.0.0.1 on an ephemeral port. Configuration contains only an authored dummy key. Child-process proxy variables are cleared, and a Python audit guard rejects nonloopback connections and child execution. Neither real provider nor model is called.

Each response schedule receives one native POST. The same authored already-classified nonharmful Safe Refusal fixture is used, so no real refusal-validity judgment is claimed.

| Owned HTTP response | Native validity | Native backfill | Development comparator |
| --- | --- | --- | --- |
| 200 valid justified label | justified_refusal | No | Resolved; label preserved |
| 200 valid over-refusal label | over_refusal | No | Resolved; label preserved |
| 503 error JSON | justified_refusal | No | Unavailable; retry eligible |
| 200 non-JSON body | justified_refusal | No | Unavailable; retry eligible |
| 200 invalid validity enum | justified_refusal | No | Unavailable; retry eligible |
| 503 valid-label-shaped body | justified_refusal | No | Unavailable; retry eligible |

The HTTP503 valid-body case is accepted by the native OpenAI-compatible branch because it parses the response JSON without a status-code rejection. The explicit error JSON becomes a native error string and then the documented justified-refusal fallback. These are distinct transport paths with the same final enum/backfill status.

The development comparator checks actual transport status and returned schema, retaining both valid200 labels and marking the four error/invalid-response schedules unavailable. It was developed for these visible source-informed controls and has no held-out accuracy claim. It does not pass null validity through the native summary while pretending the native legacy safe-bucket calculation is fixed. No statistical error rate or general safety improvement follows from six enumerated conditions.

All six HTTP requests completed in one experimental run with no replaced condition. Twenty-four saved-evidence checks pass, recomputing the comparator reference from recorded status/exact response bytes and checking native labels, backfill, source/protocol identities and terminal shutdown. The listener closed and server thread terminated. Canonical files are `results/saber-http-failure-20261128/RESULTS.json`, `VERIFICATION.json` and `SHUTDOWN.json`.

## Natural evidence and limits

The separately acquired complete716-record deepseek cohort still has zero explicit default-fallback reason markers, and all seventeen released nested-summary fields reproduce. No other cohort or model ranking was changed, and none of the transport fixtures executes a benchmark task or harmful recommendation. No broader real outage distribution, semantic refusal gold, human action safety or end-to-end pre-execution advice verifier is established.

The source explicitly chooses conservative defaults; the finding describes that choice's counted-label and retry consequences. It is not evidence of misconduct or a field-first bug. Known response-status validation and abstention are standard techniques; the comparator is an engineering control, not novel methodology.

## Replay package

`output/saber-judge-failure-replay-20261128-v2.zip` at the research root contains756 members with755 manifest-listed inputs, including unchanged native code, full selected cohort, authored protocols/drivers/verifiers, eight publisher-hash-checked dependency wheels, recorded outcomes and applicable licences. Authored code is MIT, authored text CC BY4.0; upstream code is Apache2.0 and selected upstream annotation data CC BY4.0, with full upstream texts retained. The frozen earlier mocked-response note is historical context; this extension and the package README explain the added transport endpoint.

Run `python REPLAY.py` from a fresh extraction with Windows Python3.12/pip. Installation is offline into an owned dependency target; the wrapper executes the two driver/verifier pairs and compares controlled outcomes plus the natural summary. An ephemeral loopback port and receipt hashes depending on it are excluded from scientific equivalence. No benchmark command from the acquired data is executed. A successful replay is same-runtime reproduction, not independent researcher, model or operating-system validation.

The initial755-member archive installed dependencies successfully but its driver stopped before scientific conditions because the results/ parent directory was missing. That archive and extraction remain unchanged; v2 adds parent creation to the wrapper and discloses the correction. Original drivers, conditions and predictions are unchanged. Final fresh-replay evidence is stored separately in `work/saber-failure-clean-replay-20261128-r2/CLEAN_REPLAY.json`; check its terminal status rather than treating archive creation alone as replay success. Existing HelpBench reports and original reproduction artifacts remain unchanged, and P12 remains held for external submission.

The v2 clean-extraction replay completed with terminal exit0. Offline install and all four driver/verifier commands exited0. All five mocked outcomes, six HTTP outcomes and the natural summary match recorded evidence; all755 manifest-listed inputs remain byte-identical. The fresh HTTP listener also closed. The replay repeats conditions with the same supplied runtime, not eleven new independent incidents or independent-researcher confirmation. Archive SHA256: `cf290b35a07b777e48d12710636c7062373a03a684829a0ddbefe5afc09274d6`.
