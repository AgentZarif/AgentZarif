#!/usr/bin/env python3
"""Exhaustively classify DSH extremizers in selected small prime fields."""
from __future__ import annotations

import json
from pathlib import Path

from rsr import enumerate_extremal_affine_classes, is_prime

PRIMES = [7, 11, 13, 17, 19, 23]


def main() -> None:
    rows = []
    for p in PRIMES:
        if not is_prime(p):
            raise RuntimeError(f"configured modulus {p} is not prime")
        for k in range(5, p + 1):
            for h in range(3, k // 2 + 1):
                bound = h * (k - h) + 1
                if bound >= p:
                    continue
                rows.append(enumerate_extremal_affine_classes(p, k, h))

    destination = Path(__file__).resolve().parents[1] / "data" / "bounded_search_p7_p23.json"
    destination.write_text(json.dumps({
        "scope": "p in {7,11,13,17,19,23}; k>=5; 3<=h<=floor(k/2); h(k-h)+1<p (h=2 handled by the known inverse theorem)",
        "records": rows,
    }, indent=2) + "\n", encoding="utf-8")
    exceptions = [row for row in rows if row["non_ap_classes"]]
    print(f"Wrote {len(rows)} parameter records to {destination}")
    print(f"Non-AP extremal affine classes: {len(exceptions)}")
    for row in exceptions:
        reps = [c["representative"] for c in row["classes"]
                if not c["is_affine_arithmetic_progression"]]
        print(f"p={row['p']} k={row['k']} h={row['h']}: {reps}")


if __name__ == "__main__":
    main()
