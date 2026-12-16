# Mathematical basis

Let \(T\) be a real symmetric tridiagonal matrix with diagonal \(a_1,\ldots,a_n\) and nonzero subdiagonal entries \(b_1,\ldots,b_{n-1}\). Define the leading principal-minor sequence of \(T-xI\) by

\[
p_0(x)=1,\qquad p_1(x)=a_1-x,
\]
\[
p_k(x)=(a_k-x)p_{k-1}(x)-b_{k-1}^{\,2}p_{k-2}(x).
\]

For an irreducible symmetric tridiagonal matrix, the number of sign changes in \(p_0(x),\ldots,p_n(x)\), after zero terms are removed, equals the number of eigenvalues strictly smaller than \(x\), counted with multiplicity. The entries and shift can be rational, so every recurrence operation and sign test can be exact.

A zero subdiagonal entry separates the matrix into a direct sum of smaller tridiagonal blocks. The characteristic polynomial factors across those blocks, and eigenvalue counts add. Repeated eigenvalues in the full matrix can therefore occur across separate blocks even though each irreducible block has simple spectrum.

For rational \(a<b\), the number of eigenvalues in \((a,b]\) is

\[
N((a,b])=N((-\infty,b])-N((-\infty,a]).
\]

The implementation computes the non-strict count as \(N((-\infty,x])=N((-\infty,x))+m(x)\), where \(m(x)\) is the number of blocks whose characteristic polynomial vanishes at \(x\).

## What a certificate says

Each interval cell reports an exact Sturm count for \((a,b]\). A point cell reports a rational \(x\) and its exact multiplicity. If the bisection depth or requested width is reached before a cluster separates, the tool reports the complete count in that cluster; it does not claim individual roots were isolated.

The matrix digest binds the certificate to canonical rational entries. Verification establishes a spectral statement about those entries. It does not validate a physical model or the process used to derive the matrix.

## Scope

The argument applies only to real symmetric tridiagonal matrices. The code is not a proof assistant, a general matrix eigensolver, or a general sparse spectral method. Sturm's sequence theorem itself is classical; this repository contributes a transparent exact-arithmetic implementation and reproducible checks, not a new theorem.
