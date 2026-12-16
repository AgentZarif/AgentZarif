# Exact computation record

## What is being enumerated

For a prime p, the affine group acts on subsets of F_p by

\[
A\longmapsto uA+v,\qquad u\in F_p^\times,\ v\in F_p.
\]

Every orbit of a set with at least two elements has a representative containing both 0 and 1: choose distinct x,y in A and apply z maps to (z-x)/(y-x). The search therefore enumerates only

\[
A=\{0,1\}\cup T,\qquad T\subseteq\{2,\ldots,p-1\},\quad |T|=k-2.
\]

For every such A, it computes Σ_h(A) by exact integer addition modulo p, keeps those attaining D(p,k,h)=min(p,h(k-h)+1), and identifies duplicate affine orbits by a canonical representative. Progression status is tested directly against every start a in F_p and every nonzero step d in F_p.

Complement duality reduces the search to h<=floor(k/2). The search below starts at h=3, because the two-summand case h=2 has a known inverse theorem in the non-saturated range.

## Exhaustive scope

The run covers

\[
p\in\{7,11,13,17,19,23\},\quad k\ge5,\quad
3\le h\le\lfloor k/2\rfloor,\quad h(k-h)+1<p.
\]

There are **16 admissible parameter triples** in this finite search. Every normalized set for each triple was examined. The complete output, including the number of normalized sets checked and every extremal affine class, is in data/bounded_search_p7_p23.json.

## Result

Exactly two non-arithmetic-progression extremal affine classes appeared in the search:

| Prime p | k | h | Bound | Non-AP representative |
|---:|---:|---:|---:|---|
| 11 | 6 | 3 | 10 | {0,1,2,4,5,7} |
| 17 | 8 | 3 | 16 | {0,1,2,4,10,12,13,14} |

All other extremal affine classes in the 16 parameter triples were represented by arithmetic progressions.

The two explicit examples were independently checked by a second script that lists all binom(k,h) distinct subsets and the corresponding residues. Both restricted sumsets are the whole field except for residue 4.

## Reproduce

    PYTHONPATH=src python -m unittest discover -s tests -v
    PYTHONPATH=src python scripts/run_small_search.py
    PYTHONPATH=src python scripts/write_exception_certificates.py

The code uses no third-party packages and no floating-point operations. This is exhaustive **only within the declared finite range**; it proves nothing about unsearched primes or parameter values.


## Quadratic-residue structure check

The two exceptional representatives are not arbitrary isolated patterns.

- For p=11, Q={1,3,4,5,9}, A={5} union (5+2Q), and both 2^wedge Q and 3^wedge Q equal F_11^*.
- For p=17, Q={1,2,4,8,9,13,15,16}, A=7+3Q, and 3^wedge Q equals F_17^*.

In each case all affine maps were checked. The stabilizer is exactly the set of maps x -> ux+(1-u)c with u in Q and c the displayed centre, so its order is (p-1)/2. These identities imply that the h-fold sumset of A is the whole field except hc=4.

Run:

    PYTHONPATH=src python scripts/analyze_subgroup_structure.py

The results and complete stabilizer lists are stored in data/quadratic_residue_structure.json. This is a structural explanation of the two finite examples, not a theorem that all non-progression extremizers have this form.

The committed bounded-search JSON records per-parameter counts and the exceptional representatives. Running run_small_search.py regenerates the full affine-class output, including each extremal representative.
