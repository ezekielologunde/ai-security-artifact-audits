# Custom Grant Identifiers and Shared Usage State: A MandateKit Case Study

Ezekiel Ologunde, Independent researcher, Boston, USA.

The [four-page ACM-style technical preprint](mandate_usage_domains_case_study.pdf) studies a pinned experimental SDK under explicit custom-ID/shared-store assumptions. A valid A-child choosing independent rootB's identifier consumes the raw-ID allowance consulted by B. The result is denial of B's next admission, not signature forgery or unauthorized B access.

Four original conditions distinguish colliding/shared state from distinct IDs, separate stores and wrong signer. Nine development conditions compare flat state with root-domain selection, retaining a shared ancestor budget across two children. A deliberately faulty per-leaf policy bypasses that budget; it is an authored negative control, not an upstream defect. The root adapter uses a pinned private helper and is not a production patch. Identifier namespaces are classical prior art; no field-first claim is established.

Download [reproduction.zip](reproduction.zip), extract to a fresh directory and run `python REPLAY.py` with Python 3.12. No dependency installation, network, model, real credential or external account is required. Pure-Python test crypto is explicitly recorded. The 87-member archive verifies 86 input hashes, runs four driver/verifier commands and compares all 13 condition records plus source identities. A clean extraction passed and left every packaged input unchanged. This is same-runtime replay, not independent researcher or OS validation. The unpacked reproduction directory contains the same archive members.

The [Overleaf source ZIP](source.zip) contains main.tex and the report licence. It compiled locally with acmart; no Overleaf server workflow is claimed. All four final PDF pages were visually inspected. Earlier layout overflow was corrected without changing scientific content. No arXiv or other external preprint-server submission occurred; P12 remains held.

Limits include investigator-authored local dispatch, no live actor authentication or OS file isolation, source-informed controls rather than natural incidents, and no within-root collision mitigation, counter migration, persistent state, distributed freshness, concurrency or atomic action/accounting proof. See the paper's detailed scope before reuse.

Authored text is CC BY 4.0 and authored code MIT. Selected MandateKit source retains its MIT licence and notices. The replay contains only inert fixture keys and owned files. Original upstream: [pinned MandateKit](https://github.com/major-matters/mandatekit/tree/fc6a3745ef3eab5ee1e8842f275a5666cf9ffc4f). Earlier [Swarm conformance work](https://github.com/makino-yuto/swarm-authority-conformance-2026/tree/3445a70bde48242fbc368f42f52434110690a50a) is cited rather than claimed as our contribution.
