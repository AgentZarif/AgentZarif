#!/usr/bin/env python3
"""Write exhaustive finite certificates for the two small non-AP examples."""
from __future__ import annotations

import itertools
import json
from pathlib import Path

from rsr import is_affine_arithmetic_progression, restricted_sumset, subset_sum_witnesses

EXAMPLES = [
    (11, (0, 1, 2, 4, 5, 7), 3),
    (17, (0, 1, 2, 4, 10, 12, 13, 14), 3),
]


def main() -> None:
    records = []
    for p, A, h in EXAMPLES:
        all_choices = [
            {"subset": list(choice), "sum_mod_p": sum(choice) % p}
            for choice in itertools.combinations(A, h)
        ]
        sums = sorted(restricted_sumset(A, p, h))
        witnesses = subset_sum_witnesses(A, p, h)
        records.append({
            "p": p,
            "A": list(A),
            "k": len(A),
            "h": h,
            "dsh_bound": min(p, h * (len(A) - h) + 1),
            "is_affine_arithmetic_progression": is_affine_arithmetic_progression(A, p),
            "affine_progression_candidates_checked": p * (p - 1),
            "attained_residues": sums,
            "missing_residues": sorted(set(range(p)) - set(sums)),
            "one_witness_per_attained_residue": {
                str(residue): list(choice) for residue, choice in witnesses.items()
            },
            "all_distinct_subsets_and_sums": all_choices,
        })
    path = Path(__file__).resolve().parents[1] / "data" / "exception_certificates.json"
    path.write_text(json.dumps(records, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {path}")


if __name__ == "__main__":
    main()
