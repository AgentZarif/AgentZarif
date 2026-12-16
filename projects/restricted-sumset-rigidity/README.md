# Restricted Sumset Rigidity

**A proof-first investigation of equality cases in the Dias da Silva–Hamidoune bound.**

This is a pure-mathematics project in additive combinatorics. Its central question is structural:

> Which finite subsets A of F_p attain the lower bound for the number of sums of h distinct elements?

For a finite set A and an integer h, define

\[
h^{\wedge}A=\left\{\sum_{a\in I}a:I\subseteq A,\ |I|=h\right\}\subseteq\mathbb F_p.
\]

The Dias da Silva–Hamidoune theorem states

\[
|h^{\wedge}A|\geq\min\{p,\,h|A|-h^2+1\}
=\min\{p,\,h(|A|-h)+1\}.
\]

Arithmetic progressions attain this bound. The project studies the **inverse problem**: classify all equality cases, up to affine transformations of F_p.

## A concrete first finding

A naive guess that all extremizers are arithmetic progressions is false for higher-fold restricted sums in small prime fields. Exact exhaustive computation gives, for example,

\[
p=17,\quad A=\{0,1,2,4,10,12,13,14\},\quad h=3,
\]

for which

\[
3^{\wedge}A=\mathbb F_{17}\setminus\{4\},
\qquad |3^{\wedge}A|=16=3(8-3)+1,
\]

although A is not an affine arithmetic progression. A second example occurs in F_11:

\[
A=\{0,1,2,4,5,7\},\quad h=3,\quad
3^{\wedge}A=\mathbb F_{11}\setminus\{4\}.
\]

These are finite counterexamples to an overly simple inverse conjecture, **not claims of new mathematical discoveries**. The literature search and exact scope are recorded in PRIOR_WORK.md. The current research problem is to understand the exceptional structures and determine what hypotheses force progression structure.

## Mathematical content already established

- Affine invariance: A maps to uA+v, and its h-fold restricted sumset maps to u times the old sumset plus hv.
- Complement duality: |h^A|=|(k-h)^A|, where k=|A|.
- Arithmetic-progression extremizers: the distinct h-term sums from {0,1,...,k-1} fill an integer interval of length h(k-h)+1, hence attain the finite-field lower bound after reduction modulo p.
- A finite exhaustive classification, up to affine equivalence, for the parameter range recorded in COMPUTATION.md.

## Project structure

- src/rsr/core.py — exact finite-field definitions and affine classification.
- notes/THEORY.md — definitions, proofs, reductions, and research question.
- notes/RESEARCH_NOTE.tex — short paper-style mathematical note.
- PRIOR_WORK.md — literature audit and scope distinctions.
- COMPUTATION.md — reproducible finite-search protocol and results.
- data/ — machine-readable search output and exception certificates.
- scripts/ — commands to regenerate the data.
- tests/ — exact unit tests.

The Python is **supporting mathematics**, not the main deliverable. It uses integers modulo prime p, exact subset enumeration, and the affine group of F_p; no numerical approximations are involved.

## Reproduce

Python 3.10+; no third-party packages are required.

    PYTHONPATH=src python -m unittest discover -s tests -v
    PYTHONPATH=src python scripts/run_small_search.py
    PYTHONPATH=src python scripts/write_exception_certificates.py

The full search is intentionally bounded to small primes. It is an exhaustive finite computation, not a proof of a statement for all primes.

## Research honesty

The Dias da Silva–Hamidoune bound and the classical inverse results cited here are prior work. A computational example is not a new theorem by itself. Any future claim of novelty must follow a broader literature review and a proof that the proposed statement is not already known.


## A structural pattern behind the two exceptions

A further exact check reveals that both non-progression examples are controlled by the multiplicative subgroup of nonzero quadratic residues.

For (p=17), if (Q={1,2,4,8,9,13,15,16}), then
[
A=7+3Q,qquad 3^{\wedge}Q=\mathbb F_{17}^{\times},
]
so (Sigma_3(A)=21+3\mathbb F_{17}^{\times}=\mathbb F_{17}\setminus\{4}).

For (p=11), with (Q={1,3,4,5,9}),
[
A=\{5\}\cup(5+2Q),quad
2^{\wedge}Q=3^{\wedge}Q=\mathbb F_{11}^{\times}.
]
Splitting triples according to whether they contain the centre 5 gives
[
Sigma_3(A)=15+2\mathbb F_{11}^{\times}
=\mathbb F_{11}\setminus\{4}.
]
In both cases the full affine stabilizer has multiplier group (Q), and its order is ((p-1)/2). These are exact finite identities and are a promising structural lead, not a general classification theorem.

Run `PYTHONPATH=src python scripts/analyze_subgroup_structure.py` to reproduce the checks. Results are stored in `data/quadratic_residue_structure.json`.
