#!/usr/bin/env python3
"""Small, dependency-free exact Sturm certifier for rational tridiagonal matrices."""
from fractions import Fraction
import argparse
import hashlib
import json


def q(value):
    if isinstance(value, bool) or isinstance(value, float):
        raise ValueError("use integers or rational strings, never floats")
    return Fraction(value)


def sign_variations(values):
    signs = [1 if v > 0 else -1 for v in values if v]
    return sum(a != b for a, b in zip(signs, signs[1:]))


class Tridiagonal:
    def __init__(self, diagonal, off_diagonal):
        self.d = tuple(map(q, diagonal))
        self.e = tuple(map(q, off_diagonal))
        if not self.d or len(self.e) != len(self.d) - 1:
            raise ValueError("need n diagonal and n-1 off-diagonal entries")
        cuts, start = [], 0
        for i, value in enumerate(self.e):
            if value == 0:
                cuts.append((start, i + 1))
                start = i + 1
        cuts.append((start, len(self.d)))
        self.blocks = tuple(cuts)

    def _sequence(self, a, b, x):
        p0, p1 = Fraction(1), self.d[a] - x
        seq = [p0, p1]
        for i in range(a + 1, b):
            p0, p1 = p1, (self.d[i] - x) * p1 - self.e[i - 1] ** 2 * p0
            seq.append(p1)
        return seq

    def multiplicity_at(self, x):
        x = q(x)
        return sum(self._sequence(a, b, x)[-1] == 0 for a, b in self.blocks)

    def count_lt(self, x):
        x = q(x)
        return sum(sign_variations(self._sequence(a, b, x)) for a, b in self.blocks)

    def count_leq(self, x):
        x = q(x)
        return self.count_lt(x) + self.multiplicity_at(x)

    def digest(self):
        payload = {
            "diagonal": [str(x) for x in self.d],
            "off_diagonal": [str(x) for x in self.e],
        }
        encoded = json.dumps(payload, sort_keys=True).encode()
        return hashlib.sha256(encoded).hexdigest()

    def isolate(self, tolerance="1/1000", max_depth=128):
        tol = q(tolerance)
        if tol <= 0 or max_depth < 1:
            raise ValueError("tolerance and max_depth must be positive")
        radii = [
            (abs(self.e[i - 1]) if i else 0)
            + (abs(self.e[i]) if i < len(self.e) else 0)
            for i in range(len(self.d))
        ]
        lo = min(x - r for x, r in zip(self.d, radii)) - 1
        hi = max(x + r for x, r in zip(self.d, radii)) + 1
        work, cells = [(lo, hi, 0)], []
        while work:
            a, b, depth = work.pop()
            count = self.count_leq(b) - self.count_leq(a)
            if not count:
                continue
            at_b = self.multiplicity_at(b)
            if at_b == count:
                cells.append({
                    "kind": "point", "value": str(b),
                    "count": count, "depth": depth,
                })
                continue
            if b - a <= tol or depth >= max_depth:
                cells.append({
                    "kind": "interval", "lower": str(a), "upper": str(b),
                    "convention": "(lower, upper]", "count": count,
                    "single_eigenvalue": count == 1, "depth": depth,
                })
                continue
            m = (a + b) / 2
            work.append((m, b, depth + 1))
            work.append((a, m, depth + 1))
        cells.sort(key=lambda c: q(c.get("value", c.get("lower"))))
        if sum(c["count"] for c in cells) != len(self.d):
            raise ArithmeticError("certificate cells do not cover the spectrum")
        return {
            "schema": "spectracert-certificate/v1",
            "method": "exact-sturm-bisection",
            "matrix_sha256": self.digest(),
            "matrix_order": len(self.d),
            "tolerance": str(tol),
            "cells": cells,
        }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="JSON with diagonal and off_diagonal arrays")
    parser.add_argument("--tolerance", default="1/1000")
    parser.add_argument("--max-depth", type=int, default=128)
    args = parser.parse_args()
    with open(args.input, encoding="utf-8") as stream:
        data = json.load(stream)
    matrix = Tridiagonal(data["diagonal"], data["off_diagonal"])
    print(json.dumps(matrix.isolate(args.tolerance, args.max_depth), indent=2))


if __name__ == "__main__":
    main()
