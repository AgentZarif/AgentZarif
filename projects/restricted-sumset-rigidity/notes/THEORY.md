# Mathematical foundation and first deductions

## 1. The object

Let p be prime, and let A be a subset of F_p with |A|=k. For 0<=h<=k, set

\[
\Sigma_h(A)=h^{\wedge}A
=\left\{\sum_{a\in I}a\pmod p:I\subseteq A,\ |I|=h\right\}.
\]

The Dias da Silva–Hamidoune theorem gives

\[
|\Sigma_h(A)|\geq D(p,k,h):=\min\{p,h(k-h)+1\}.
\tag{1}
\]

We call A DSH-extremal if equality holds. The project focuses on the non-saturated range

\[
h(k-h)+1<p,
\tag{2}
\]

where the lower bound is strictly smaller than the whole field and a structural classification is meaningful.

## 2. Two exact symmetries

### Lemma 1 — affine invariance

For u in F_p^× and v in F_p, let A'=uA+v. Then

\[
\Sigma_h(A')=u\Sigma_h(A)+hv.
\]

**Proof.** A typical element of Σ_h(A') is a sum of h distinct terms ua_i+v, hence equals u(a_1+...+a_h)+hv. Conversely every such image comes from the same selected elements of A. Since multiplication by u≠0 and translation are bijections of F_p, the cardinality is unchanged. □

Thus DSH-extremality and the property of being an affine arithmetic progression are invariant under the affine group AGL(1,p).

### Lemma 2 — complement duality

Let s(A)=sum of all elements of A. Then

\[
\Sigma_h(A)=s(A)-\Sigma_{k-h}(A),
\]

and in particular

\[
|\Sigma_h(A)|=|\Sigma_{k-h}(A)|.
\tag{3}
\]

**Proof.** The complement map I maps to A\I is a bijection from the h-element subsets of A to the (k-h)-element subsets. For each I, the sums over I and A\I add to s(A). This is exactly the asserted set identity. □

Consequently it is enough to investigate h<=k/2.

## 3. Arithmetic progressions are extremizers

### Lemma 3 — consecutive-index subset sums form an interval

For integers k>=h>=1,

\[
\left\{i_1+\cdots+i_h:0\le i_1<\cdots<i_h\le k-1\right\}
=
\left[\frac{h(h-1)}2,\frac{h(2k-h-1)}2\right]\cap\mathbb Z.
\tag{4}
\]

**Proof.** The minimum is obtained at (i_1,...,i_h)=(0,1,...,h-1), and the maximum at (k-h,...,k-1). To show there are no gaps, use induction on k. The set of sums splits into those that omit k-1 and those that contain it:

\[
S(k,h)=S(k-1,h)\cup((k-1)+S(k-1,h-1)).
\]

By induction both pieces are integer intervals. The lower endpoint of the second interval is at most one more than the upper endpoint of the first because

\[
(k-1)+\frac{(h-1)(h-2)}2-\frac{h(2k-h-3)}2
=k-h(k-h)\le1,
\]

where 1<=h<=k-1 implies h(k-h)>=k-1. Hence the two intervals overlap or are adjacent, proving (4). The boundary cases h=0 and h=k are immediate. □

### Proposition 4 — progression extremizers

If

\[
A=\{a+id:0\le i<k\}\subseteq\mathbb F_p,\qquad d\ne0,
\]

then

\[
|\Sigma_h(A)|=\min\{p,h(k-h)+1\}.
\]

**Proof.** Each h-sum has the form

\[
ha+d(i_1+\cdots+i_h),
\]

where the indices are distinct in {0,...,k-1}. By Lemma 3, the integer sums form a consecutive interval with

\[
\frac{h(2k-h-1)}2-\frac{h(h-1)}2+1
=h(k-h)+1
\]

terms. Multiplication by d≠0 and addition of ha preserve cardinality before reduction. Modulo p, an interval of m consecutive integers has exactly min(p,m) residues. □

## 4. The inverse problem

The principal object of study is

\[
\mathcal E(p,k,h)=\{A\subseteq\mathbb F_p:|A|=k,\,
|\Sigma_h(A)|=D(p,k,h)\}/\operatorname{AGL}(1,p).
\]

The question is to determine this set of affine-equivalence classes.

Established special cases must be separated from the open-ended higher-fold question:

- For h=2, Károlyi's inverse restricted-addition theorem states that if k>=5 and p>2k-3, equality implies that A is an arithmetic progression. By Lemma 2, the same conclusion applies to h=k-2.
- For finite sets of integers (not residue classes modulo p), Nathanson proved that for k>=5, 2<=h<=k-2, equality |S_h(A)|=h(k-h)+1 forces an arithmetic progression.
- The finite-field problem for h>=3 is not settled by simply importing the integer theorem: modular wrap-around changes the ordering argument.

## 5. Exact exceptional examples

For

\[
p=17,\quad A=\{0,1,2,4,10,12,13,14\},\quad h=3,
\]

there are binom(8,3)=56 distinct 3-element subsets. Exact enumeration gives

\[
\Sigma_3(A)=\{0,1,2,3,5,6,7,8,9,10,11,12,13,14,15,16\}
=\mathbb F_{17}\setminus\{4\}.
\]

Thus |Σ_3(A)|=16=3(8-3)+1<p. The set is not an affine arithmetic progression: all 17*16=272 possible ordered start/step pairs (a,d), d≠0, were checked against the defining progression set.

A second example is

\[
p=11,\quad A=\{0,1,2,4,5,7\},\quad h=3,
\]

for which Σ_3(A)=F_11\{4}, so |Σ_3(A)|=10=3(6-3)+1, again with no affine-progression representation.

The machine-readable files in data/exception_certificates.json list every distinct h-subset and its sum, plus a witness for each attained residue. These are finite certificates, not proofs of a general classification theorem.

## 6. Research question, not a premature conjecture

The simplest possible inverse statement — “every DSH-extremal set is an affine arithmetic progression” — is false. The next task is not to patch it with an arbitrary exception list. It is to identify the structural mechanism behind the non-progression classes and determine whether there are uniform hypotheses, depending on p,k,h, under which progression rigidity returns.

Immediate subproblems:

1. Classify the non-progression affine classes in the two examples above and determine whether they belong to a known family.
2. Extend the exhaustive classification to larger primes, while exploiting affine normalization, complement duality, and stabilizers to avoid redundant work.
3. Prove or disprove a stability statement: if |Σ_h(A)| is only slightly above the DSH minimum, must A lie in a short arithmetic progression under suitable density assumptions?
4. Compare higher-fold equality with the newer inverse theory for two-set restricted sums, without conflating the two problems.

No general theorem beyond the propositions above and the finite exhaustive results is claimed at this stage.


## 7. A quadratic-residue mechanism in both computed exceptions

The two non-progression examples have a common structure that is not apparent from their initial representatives. Let (Q_p) denote the nonzero quadratic residues in (mathbb F_p).

For (p=17),
[
Q_{17}=\{1,2,4,8,9,13,15,16\},qquad
A=7+3Q_{17}.
]
Direct exact enumeration gives
[
3^{\wedge}Q_{17}=\mathbb F_{17}^{\times}.
]
Affine invariance therefore gives
[
\Sigma_3(A)=21+3\mathbb F_{17}^{\times}
=\mathbb F_{17}\setminus\{4\}.
]
The DSH bound is (3(8-3)+1=16), so this is extremal.

For (p=11),
[
Q_{11}=\{1,3,4,5,9\},qquad A=\{5\}\cup(5+2Q_{11}).
]
Exact enumeration gives
[
2^{\wedge}Q_{11}=3^{\wedge}Q_{11}
=\mathbb F_{11}^{\times}.
]
Every three-element subset of A either contains the centre 5 and two elements of (5+2Q_{11}), or contains three elements of (5+2Q_{11}). Consequently
[
\Sigma_3(A)
=(15+2(2^{\wedge}Q_{11}))
\cup(15+2(3^{\wedge}Q_{11}))
=15+2\mathbb F_{11}^{\times}
=\mathbb F_{11}\setminus\{4\}.
]
The DSH bound is (3(6-3)+1=10).

### Exact affine stabilizers

For both examples, exhaustive checking of every (u\in\mathbb F_p^\times) and (v\in\mathbb F_p) gives
[
\operatorname{Stab}_{\operatorname{AGL}(1,p)}(A)
=\{x\mapsto ux+(1-u)c:u\in Q_p\},
]
where c=7 for p=17 and c=5 for p=11. The stabilizer orders are 8 and 5 respectively, exactly ((p-1)/2). Thus the multiplier groups are the full nonzero quadratic-residue subgroups.

This observation explains the two extremizers by a small multiplicative subgroup whose restricted sums cover all nonzero field elements. It is not yet a general theorem: both cases are finite and small. The next question is whether highly symmetric non-progression extremizers in larger prime fields can be organized through cosets of multiplicative subgroups (H\leq\mathbb F_p^\times) satisfying (h^{\wedge}H=\mathbb F_p^\times), or related unions with a fixed centre.
