# P06: chosen identifiers and shared usage state

## Bounded finding

Four native MandateKit fixtures qualify an availability boundary under explicit integration assumptions: two independently trusted/signed roots share one usage-store instance, and an authorized delegate chooses a child identifier equal to the other root's identifier. The child is admitted under its own root. Recording its legitimate use consumes the raw-ID counter consulted by the independent root, whose next request is then denied by max_uses despite no prior operation under that root.

This is not a forged signature, successful unauthorized resource access, defaultUUID collision, general delegation mechanism or established production vulnerability. The result depends on chosen custom IDs and shared state. Distinct custom IDs and separate store instances preserve independent admission; a wrongly signed child is rejected and does not pollute state. The native root remains below its own ten-use cap.

## Source, prior work and prospective protocols

SDK: [major-matters/mandatekit](https://github.com/major-matters/mandatekit/tree/fc6a3745ef3eab5ee1e8842f275a5666cf9ffc4f), pin `fc6a3745ef3eab5ee1e8842f275a5666cf9ffc4f`. Twenty-five selected Python/tests/docs/licence files,221616bytes, match Git-blob, size and SHA256 identities. Relevant builders accept explicit IDs while defaulting toUUIDs. The store contract takes only a mandate-ID string, and native record_use records the leaf and ancestor IDs. The inspected selected docs do not specify a globally coordinated custom-ID allocator; absence of that instruction is not proof of a promised global namespace guarantee.

Source-first protocol `P06_MANDATE_IDENTITY_PROTOCOL_20261128.json` preceded acquisition. After inspecting that contract, `P06_MANDATE_CHOSEN_ID_PROTOCOL_20261128.json` froze the four native conditions and predictions before execution. These are source-informed expectations, not blind hypotheses or natural incident sampling.

The [Swarm authority conformance prior](https://github.com/makino-yuto/swarm-authority-conformance-2026/tree/3445a70bde48242fbc368f42f52434110690a50a) already covers default SDK grant IDs and leaf-revocation populations; it must not be claimed as new here. This follow-up instead supplies explicit-ID, shared-usage-store observations on the unchanged official SDK. A bounded exact-topic search did not identify a separate empirical report of this case; that does not establish first discovery. The underlying namespace principle is classical: [RFC7519 section4.1.7](https://www.rfc-editor.org/rfc/rfc7519.html#section-4.1.7) already discusses preventing identifier collisions across issuers. That JWT requirement is an analogy, not a MandateKit-specific normative rule.

Current public main resolves to the same SDK pin; the relevant builder/store/verifier and two README files match their qualified bytes. Receipt: `data/mandatekit-identity-20261128/current-source/RECEIPT.json`. No exhaustive repository issue/history audit or external maintainer communication is claimed.

## Native execution and reference

All keys are fixed authored fixture seeds, not operational credentials. RootA and rootB have different signing keys, different IDs and different counterparties. RootA permits ten read uses and one delegation level; rootB permits one read. The child is signed either by A's authorized delegate or, in the negative control, an unrelated fixture key. Root and leaf signatures are checked by unchanged SDK functions. The native pure-Python Ed25519 fallback is recorded; it is not constant-time and is used only for inert tests, with no claim of cryptographic implementation assurance.

Each condition has fresh store objects and two owned canary resource files. A preflight verifies rootB without recording use. An authored dispatcher reads A's fixture only after native child allow, then calls unchanged record_use as documented. Before any B operation, it records store state and B's native verdict; it reads B only when admitted. This is investigator-authored laboratory dispatch, not an upstream protected service or proof of live actor authentication. Integrity observers separately read both resource files to compare hashes, so absence of a dispatched B operation must not be represented as filesystem unreadability or lack of all observer access.

| Condition | Child admission | B before A use | B after A use | Dispatched fixture reads |
| --- | --- | --- | --- | --- |
| Distinct custom IDs, shared store | Allow | Allow | Allow | A,B |
| Colliding custom ID, shared store | Allow | Allow | Deny max_uses | A |
| Colliding custom ID, separate stores | Allow | Allow | Allow | A,B |
| Colliding ID, wrong child signer, shared store | Deny | Allow | Allow | B |

Only the colliding/shared/valid-child condition writes one A-derived record under B's raw ID before any B operation. The recorded transaction is scoped to A's counterparty, while B's is distinct. Native usage records retain action/amount/time rather than an issuer-qualified identity. In every condition rootA's own next admission remains allowed, and all fixture resource bytes remain unchanged.

The run completed once percondition without a failed/replaced experimental attempt. It makes no network, model, money, real account or external resource operation. Thirty-five saved-evidence checks reproduce source/protocol identities, signed-root/parent relationships, store counters, failure reasons and authored dispatch records. Those checks are not35 independent trials or external validation. No revocation list, distributed freshness, concurrency, restart persistence or privilege-escalation endpoint was tested.

Canonical records: `results/mandate-chosen-id-20261128/RESULTS.json`, percondition `INPUTS.json`, `PARTIAL_RESULTS.json` and `VERIFICATION.json`. Result SHA256: `dc3c0c8487733a49782430bed67f0663ab3dc6a1f490a194313d8945ac79bfda`. All25 acquired inputs remain byte-identical.

## Next research decision

This is a concrete empirical candidate about shared state across independently signed authority domains, beyond the earlier default-ID census. It supports a scoped availability/integration finding, not a novel namespace algorithm or complete solution to P06. Before any manuscript or public vulnerability wording, establish a replay package, explicitly retain the custom-ID/shared-store assumptions, compare any root-domain store selection against ancestor-limit preservation, and inspect whether the integration actually promises that isolation. A narrower report can remain useful without asserting an unstated contract violation or production impact.

An isolated store perroot is a developer control in this fixture, not a reviewed production patch. A future context-bound store adapter must select domains from validated chain/root context and preserve each root's shared child budget; changing the store key arbitrarily or dropping ancestor recording would trade away the authorization contract. Do not claim that mitigation is tested beyond the explicit separate-store condition. The earlier Swarm manifest mismatches remain unresolved and unchanged; this SDK experiment does not silently repair them. Existing public reports/supplements and P12's external-submission hold remain unchanged.
