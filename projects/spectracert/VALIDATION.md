# Validation record — SpectraCert 0.1.0

Date: 2026-12-16

## Deterministic tests

The full package test suite was run with:

```bash
PYTHONPATH=. python -m unittest discover -s tests -v
```

Result: **13 tests passed**. Coverage includes exact counts, zero entries in Sturm sequences, block decomposition, repeated rational eigenvalues, rational inputs, rejection of floating-point inputs, irrational roots enclosed by rational intervals, exact point eigenvalues, tampered certificates, matrix mismatch, and depth-limited clusters.

## Independent numerical cross-check

A seeded differential check compared exact Sturm counts to NumPy `eigvalsh` for **4,325 matrix/shift pairs** from 300 random integer symmetric tridiagonal matrices of orders 1–8. Integer shifts numerically too close to an eigenvalue were excluded. All comparisons agreed.

This is a sanity check, not a proof. The exact Sturm theorem is the basis of the certificates; NumPy was used only as an independent floating-point cross-check.

## Larger exact run and performance boundary

A 32 × 32 tridiagonal matrix was isolated into 32 certificate cells, and its certificate passed the exact verifier. A 200 × 200 exact-rational stress attempt exceeded the available execution window; no result or performance claim is made for that size. Rational numerator/denominator growth can become expensive, so larger-scale performance remains unbenchmarked.

## Known boundary

The certificate proves the stated eigenvalue counts for the exact rational matrix supplied to the program. It does not prove that the matrix is the correct representation of a physical or scientific model.
