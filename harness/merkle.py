#!/usr/bin/env python3
"""Merkle integrity harness [modelled on SHAMap principles].

SHA-256 binary Merkle tree over 8 deterministic leaves. Cases:
valid verification, tampered leaf, missing node, root mismatch.
"""
import hashlib


def h(data):
    return hashlib.sha256(data).digest()


LEAVES = [f"account-state-{i}".encode() for i in range(8)]


def root(leaves):
    level = [h(x) for x in leaves]
    while len(level) > 1:
        level = [h(level[i] + level[i + 1])
                 for i in range(0, len(level), 2)]
    return level[0]


def proof(leaves, idx):
    level = [h(x) for x in leaves]
    path = []
    while len(level) > 1:
        sibling = idx ^ 1
        path.append(level[sibling])
        level = [h(level[i] + level[i + 1])
                 for i in range(0, len(level), 2)]
        idx //= 2
    return path


def verify(leaf, idx, path, expected_root):
    node = h(leaf)
    for sibling in path:
        node = h(node + sibling) if idx % 2 == 0 else h(sibling + node)
        idx //= 2
    return node == expected_root


if __name__ == "__main__":
    r = root(LEAVES)
    print(f"leaves={len(LEAVES)} root_sha256={r.hex()}")
    cases = {}
    cases["valid"] = "ACCEPT" if verify(LEAVES[3], 3, proof(LEAVES, 3), r) else "REJECT"
    print(f"case=valid leaf=3 result={cases['valid']}")
    tampered = b"account-state-3-tampered"
    cases["tampered-leaf"] = "REJECT tampered" if not verify(
        tampered, 3, proof(LEAVES, 3), r) else "ACCEPT"
    print(f"case=tampered-leaf result={cases['tampered-leaf']}")
    # Missing node: proof path truncated (sibling subtree unavailable)
    short = proof(LEAVES, 3)[:-1]
    cases["missing-node"] = "REJECT missing-node" if not verify(
        LEAVES[3], 3, short, r) else "ACCEPT"
    print(f"case=missing-node proof_len={len(short)} "
          f"result={cases['missing-node']}")
    other_root = root([b"other"] * 8)
    cases["root-mismatch"] = "REJECT root-mismatch" if not verify(
        LEAVES[3], 3, proof(LEAVES, 3), other_root) else "ACCEPT"
    print(f"case=root-mismatch result={cases['root-mismatch']}")
    expected = {"valid": "ACCEPT", "tampered-leaf": "REJECT tampered",
                "missing-node": "REJECT missing-node",
                "root-mismatch": "REJECT root-mismatch"}
    ok = cases == expected
    for k in sorted(cases):
        print(f"result case={k} final={cases[k]} expected={expected[k]}")
    print(f"harness={'PASS' if ok else 'FAIL'}")
    raise SystemExit(0 if ok else 1)
