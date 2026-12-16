# Prior-work audit and novelty boundaries

This project is an investigation, not a claim that the restricted-sumset inequality is new.

## Core theorem: direct problem

Dias da Silva and Hamidoune proved the lower bound for sums of h distinct elements in a prime cyclic group:

\[
|h^{\wedge}A|\ge\min\{p,h|A|-h^2+1\}.
\]

A later proof using the polynomial method was given by Alon, Nathanson, and Ruzsa. The project treats this as established background.

References:

- J. A. Dias da Silva and Y. O. Hamidoune, “Cyclic spaces for Grassmann derivatives and additive theory,” Bull. London Math. Soc. 26 (1994), 140–146.
- N. Alon, M. B. Nathanson, and I. Z. Ruzsa, “Adding distinct congruence classes modulo a prime,” Amer. Math. Monthly 102 (1995), 250–255.
- N. Alon, M. B. Nathanson, and I. Z. Ruzsa, “The polynomial method and restricted sums of congruence classes,” J. Number Theory 56 (1996), 404–417. DOI: 10.1006/jnth.1996.0029.

## Integer inverse theorem: different ambient group

M. B. Nathanson, “Inverse Theorems for Subset Sums,” Transactions of the AMS 347 (1995), 1409–1430, proves that for a set of k>=5 integers and 2<=h<=k-2, equality in the integer bound

\[
|S_h(A)|=h(k-h)+1
\]

forces A to be an arithmetic progression. This is a theorem in the integers; it cannot be applied without proof to F_p, where wrap-around invalidates the natural ordering argument.

- Nathanson's paper: https://www.theoryofnumbers.com/melnathanson/pdfs/nath1995-83.pdf

## Two-summand inverse theorem in prime fields

Gyula Károlyi, “An inverse theorem for the restricted set addition in Abelian groups,” proves that for A in Z/pZ with |A|=k>=5 and p>2k-3,

\[
|A\dotplus A|=2k-3
\]

holds if and only if A is an arithmetic progression. Complement duality gives the same statement for h=k-2. The present project is aimed at the genuinely higher-fold range 3<=h<=k-3.

- Károlyi's paper: https://karolyigy.web.elte.hu/inverse4.pdf, especially Theorem 7 and the discussion preceding it.

## Inverse and stability results for the two-fold problem

V. Vu and P. M. Wood, “The inverse Erdős–Heilbronn problem,” Electronic Journal of Combinatorics 16 (2009), R100, prove an asymptotically complete structural result for sets with small two-fold restricted sumset. This is important neighboring work, but it is not a classification of arbitrary higher-fold equality cases.

- Vu and Wood (2009): https://www.combinatorics.org/ojs/index.php/eljc/article/download/v16i1r100/pdf

## Recent restricted critical-pair work (2026)

Peidong Liu and Guoyou Qian, “On the critical pairs of restricted sumsets in Z/pZ,” Finite Fields and Their Applications 116 (December 2026), article 102867, study the inverse problem for two sets A,B in the restricted sumset A-hat-plus-B, principally with |A| not equal to |B|, and provide a complete solution when at least one set is an arithmetic progression. Their abstract explicitly says the general unequal-size critical-pair problem remains unsolved and proposes a stronger conjecture in a non-progression regime. This is an adjacent but distinct problem from the single-set h-fold inverse problem pursued here.

- Liu and Qian (2026), DOI 10.1016/j.ffa.2026.102867: https://doi.org/10.1016/j.ffa.2026.102867

## Project's current novelty claim

**No novelty claim is made.** The first deliverable is a reproducible finite classification and a careful map of the inverse problem. The two non-AP examples are computationally verified test cases; they may be known. Before proposing a new theorem, the next literature pass must search specifically for higher-fold equality cases in prime cyclic groups and compare any candidate structural family with existing work on restricted sums, critical pairs, and subset-sum inverses.
