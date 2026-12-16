"""Exact finite-field tools for restricted-sumset experiments.

This module is deliberately small and transparent. The mathematical
objects are finite subsets of F_p, represented by integers 0,...,p-1.
No floating-point arithmetic is used.
"""
from __future__ import annotations

from itertools import combinations
from math import isqrt
from typing import Iterable


class RSRInputError(ValueError):
    """Raised when a finite-field experiment has invalid input."""


def is_prime(n: int) -> bool:
    """Return whether n is prime (deterministic trial division)."""
    if isinstance(n, bool) or not isinstance(n, int) or n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    limit = isqrt(n)
    d = 3
    while d <= limit:
        if n % d == 0:
            return False
        d += 2
    return True


def normalize_set(A: Iterable[int], p: int) -> tuple[int, ...]:
    """Validate and return A as a sorted tuple of distinct residues mod p."""
    if not is_prime(p):
        raise RSRInputError("p must be prime")
    values = tuple(A)
    if any(isinstance(x, bool) or not isinstance(x, int) for x in values):
        raise RSRInputError("set elements must be integers")
    residues = tuple(sorted({x % p for x in values}))
    if len(residues) != len(values):
        raise RSRInputError("A must contain distinct residues modulo p")
    return residues


def _restricted_sumset_normalized(A: tuple[int, ...], p: int, h: int) -> frozenset[int]:
    """Internal kernel; A and parameters have already been validated."""
    if h == 0:
        return frozenset({0})
    return frozenset(sum(choice) % p for choice in combinations(A, h))


def restricted_sumset(A: Iterable[int], p: int, h: int) -> frozenset[int]:
    """Compute h^wedge A = sums of h distinct elements, modulo p."""
    A = normalize_set(A, p)
    if isinstance(h, bool) or not isinstance(h, int) or not (0 <= h <= len(A)):
        raise RSRInputError("h must be an integer with 0 <= h <= |A|")
    return _restricted_sumset_normalized(A, p, h)


def affine_image(A: Iterable[int], p: int, multiplier: int, shift: int) -> tuple[int, ...]:
    """Apply x -> multiplier*x + shift in F_p (multiplier must be nonzero)."""
    A = normalize_set(A, p)
    if not isinstance(multiplier, int) or multiplier % p == 0:
        raise RSRInputError("multiplier must be nonzero modulo p")
    if not isinstance(shift, int):
        raise RSRInputError("shift must be an integer")
    return tuple(sorted((multiplier * x + shift) % p for x in A))


def canonical_affine_representative(A: Iterable[int], p: int) -> tuple[int, ...]:
    """Lexicographically least representative under the affine group of F_p."""
    A = normalize_set(A, p)
    return min(
        affine_image(A, p, multiplier, shift)
        for multiplier in range(1, p)
        for shift in range(p)
    )


def is_affine_arithmetic_progression(A: Iterable[int], p: int) -> bool:
    """Test whether A={a+i*d:0<=i<|A|} for some a and nonzero d in F_p."""
    A = normalize_set(A, p)
    k = len(A)
    if k <= 2:
        return True
    target = set(A)
    return any(
        {(a + i * d) % p for i in range(k)} == target
        for a in range(p)
        for d in range(1, p)
    )


def subset_sum_witnesses(A: Iterable[int], p: int, h: int) -> dict[int, tuple[int, ...]]:
    """Return one h-subset witnessing each attained residue."""
    A = normalize_set(A, p)
    if not (0 <= h <= len(A)):
        raise RSRInputError("h must satisfy 0 <= h <= |A|")
    witnesses: dict[int, tuple[int, ...]] = {}
    for choice in combinations(A, h):
        witnesses.setdefault(sum(choice) % p, choice)
    return dict(sorted(witnesses.items()))


def complement_duality_check(A: Iterable[int], p: int, h: int) -> bool:
    """Check |h^wedge A|=|(k-h)^wedge A| via complement duality."""
    A = normalize_set(A, p)
    k = len(A)
    if not (0 <= h <= k):
        raise RSRInputError("h must satisfy 0 <= h <= |A|")
    return len(restricted_sumset(A, p, h)) == len(restricted_sumset(A, p, k - h))


def enumerate_extremal_affine_classes(p: int, k: int, h: int) -> dict:
    """Exhaustively enumerate affine classes of DSH-extremal k-sets.

    Every affine class has a representative containing 0 and 1: choose
    distinct x,y in A and apply z -> (z-x)/(y-x). Thus it is enough to
    enumerate A={0,1} union T with T subset {2,...,p-1}.
    """
    if not is_prime(p):
        raise RSRInputError("p must be prime")
    if not (1 <= k <= p):
        raise RSRInputError("k must satisfy 1 <= k <= p")
    if not (0 <= h <= k):
        raise RSRInputError("h must satisfy 0 <= h <= k")
    if k < 2:
        normalized_sets = [tuple(range(k))]
    else:
        normalized_sets = ((0, 1) + tail for tail in combinations(range(2, p), k - 2))

    theoretical = min(p, h * (k - h) + 1)
    extremal_normalized_count = 0
    classes: dict[tuple[int, ...], dict] = {}

    for A in normalized_sets:
        if len(_restricted_sumset_normalized(A, p, h)) != theoretical:
            continue
        extremal_normalized_count += 1
        rep = canonical_affine_representative(A, p)
        if rep not in classes:
            classes[rep] = {
                "representative": list(rep),
                "is_affine_arithmetic_progression": is_affine_arithmetic_progression(rep, p),
            }

    ordered_classes = [classes[key] for key in sorted(classes)]
    non_ap = [entry for entry in ordered_classes if not entry["is_affine_arithmetic_progression"]]
    from math import comb
    return {
        "p": p,
        "k": k,
        "h": h,
        "dsh_bound": theoretical,
        "normalized_sets_checked": comb(p - 2, k - 2) if k >= 2 else 1,
        "normalized_extremizers": extremal_normalized_count,
        "affine_extremal_classes": len(ordered_classes),
        "non_ap_classes": len(non_ap),
        "classes": ordered_classes,
    }


def affine_stabilizer(A: Iterable[int], p: int) -> tuple[tuple[int, int], ...]:
    """Return every (u,v) in AGL(1,p) satisfying uA+v=A."""
    A = normalize_set(A, p)
    target = set(A)
    return tuple(
        (u, v)
        for u in range(1, p)
        for v in range(p)
        if {(u * x + v) % p for x in A} == target
    )


def quadratic_residues(p: int) -> frozenset[int]:
    """Return the nonzero quadratic residues in the prime field F_p."""
    if not is_prime(p):
        raise RSRInputError("p must be prime")
    return frozenset((x * x) % p for x in range(1, p))


def quadratic_residue_decomposition(A: Iterable[int], p: int) -> dict | None:
    """Find A=c+dQ or A={c} union (c+dQ), for nonzero squares Q.

    This exact pattern detector is a finite-search aid, not a general
    classification theorem. The returned center and scale are witnesses.
    """
    A = normalize_set(A, p)
    target = set(A)
    Q = quadratic_residues(p)
    for center in range(p):
        for scale in range(1, p):
            orbit = {(center + scale * q) % p for q in Q}
            if target == orbit:
                kind = "quadratic-residue-coset"
            elif target == orbit | {center}:
                kind = "center-plus-quadratic-residue-coset"
            else:
                continue
            return {
                "type": kind,
                "center": center,
                "scale": scale,
                "quadratic_residues": sorted(Q),
                "orbit": sorted(orbit),
                "stabilizer": [list(pair) for pair in affine_stabilizer(A, p)],
            }
    return None
