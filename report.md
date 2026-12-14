# Postfiatd ledger-sync and SHAMap integrity assessment

Pinned postfiatorg/postfiatd `0085a1ff885d6a446369cf73a4430f75af22be55`.
[source]/[modelled].

## Inventory [source]

| Element | Evidence |
|---|---|
| SHAMap class, state enum, getHash | https://github.com/postfiatorg/postfiatd/blob/0085a1ff885d6a446369cf73a4430f75af22be55/src/xrpld/shamap/SHAMap.h#L49-L203 |
| Missing-node batch size 256 | https://github.com/postfiatorg/postfiatd/blob/0085a1ff885d6a446369cf73a4430f75af22be55/src/xrpld/app/ledger/detail/InboundLedger.cpp#L62 |
| Missing state-map nodes fetch | https://github.com/postfiatorg/postfiatd/blob/0085a1ff885d6a446369cf73a4430f75af22be55/src/xrpld/app/ledger/detail/InboundLedger.cpp#L650 |
| Missing tx-map nodes fetch | https://github.com/postfiatorg/postfiatd/blob/0085a1ff885d6a446369cf73a4430f75af22be55/src/xrpld/app/ledger/detail/InboundLedger.cpp#L723 |
| Missing ledger header warning path | https://github.com/postfiatorg/postfiatd/blob/0085a1ff885d6a446369cf73a4430f75af22be55/src/xrpld/app/ledger/detail/InboundLedger.cpp#L870 |

## Harness [modelled]

SHA-256 Merkle tree, 8 leaves: valid ACCEPT, tampered-leaf REJECT,
missing-node REJECT (truncated proof), root-mismatch REJECT.
SHAMap itself is a radix tree with SHA-512-half node hashes; the
harness models the integrity property, not the exact node format —
labelled limitation.

## Findings

1. **MEDIUM** [source] Sync depends on peers serving missing nodes
   in batches of 256; withholding peers slow acquisition
   (InboundLedger.cpp#L62).
2. **MEDIUM** [modelled] Root hash is the trust anchor: any leaf
   tamper or missing subtree is detectable only against a trusted
   root (validated ledger header).
3. **LOW** [source] Missing-header path is a warning, relying on
   retry/other peers for liveness.

Remediation: monitor sync state duration, peer diversity for node
fetch, alert on repeated missing-node stalls.

Claim index: inventory→permalinks, cases→evidence/harness.log,
digests→evidence/SHA256SUMS verified in CI before regeneration.
