#!/usr/bin/env python3
"""Verify the quadratic-residue structure found in the exceptional examples."""
from __future__ import annotations
import json
from pathlib import Path
from rsr import affine_stabilizer, quadratic_residue_decomposition, quadratic_residues, restricted_sumset

EXAMPLES = [
    (11, (0, 1, 2, 4, 5, 7), 3, (2, 3)),
    (17, (0, 1, 2, 4, 10, 12, 13, 14), 3, (3,)),
]

def main() -> None:
    records = []
    for p, A, h, q_orders in EXAMPLES:
        Q = quadratic_residues(p)
        desc = quadratic_residue_decomposition(A, p)
        if desc is None:
            raise AssertionError(f"no quadratic-residue decomposition for p={p}")
        q_sumsets = {str(j): sorted(restricted_sumset(Q, p, j)) for j in q_orders}
        if any(values != list(range(1, p)) for values in q_sumsets.values()):
            raise AssertionError(f"unexpected Q sumset for p={p}: {q_sumsets}")
        actual = sorted(restricted_sumset(A, p, h))
        missing = sorted(set(range(p)) - set(actual))
        predicted_missing = (h * desc["center"]) % p
        if missing != [predicted_missing]:
            raise AssertionError((p, missing, predicted_missing))
        stabilizer = [list(pair) for pair in affine_stabilizer(A, p)]
        expected = [[u, ((1-u)*desc["center"]) % p] for u in sorted(Q)]
        if stabilizer != expected:
            raise AssertionError(f"stabilizer mismatch for p={p}: {stabilizer}")
        records.append({
            "p": p, "A": list(A), "k": len(A), "h": h,
            "decomposition": desc,
            "quadratic_residue_h_fold_sums": q_sumsets,
            "affine_stabilizer": stabilizer,
            "stabilizer_order": len(stabilizer),
            "stabilizer_multiplier_group": "nonzero quadratic residues",
            "restricted_sumset_of_A": actual,
            "missing_residue": missing[0],
            "sumset_identity": f"Sigma_{h}(A) = {h*desc['center']} + {desc['scale']} * F_{p}^*",
        })
    path = Path(__file__).resolve().parents[1] / "data" / "quadratic_residue_structure.json"
    path.write_text(json.dumps(records, indent=2) + "\n", encoding="utf-8")
    print(f"Verified and wrote subgroup structure for {len(records)} examples: {path}")

if __name__ == "__main__":
    main()
