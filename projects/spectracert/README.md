# SpectraCert

**Exact rational certificates for symmetric tridiagonal eigenvalues.**

SpectraCert takes a real symmetric tridiagonal matrix with rational entries and isolates its eigenvalues in rational intervals. Its counting path uses exact Python `fractions.Fraction` arithmetic. It does not ask a floating-point eigensolver where the roots are.

## Why this is useful

A numerical eigenvalue is an approximation. For real symmetric tridiagonal matrices, the Sturm sequence theorem gives an exact count of eigenvalues below a rational shift. Repeated bisection turns these counts into rational enclosures that can be independently checked.

This is an implementation of established mathematics, **not a claim to have discovered Sturm's theorem or a new spectral invariant**.

## What is implemented

- Exact counts of eigenvalues strictly below and less than or equal to a rational number.
- Automatic decomposition when an off-diagonal coupling is zero.
- Rational bisection and exact rational point cells when a root is encountered.
- Multiplicity counting across independent blocks.
- A deterministic matrix SHA-256 digest in each certificate.
- A command-line JSON interface; standard library only.

## Run

Requires Python 3.10 or newer.

```bash
python spectracert.py examples/path_laplacian.json > certificate.json
```

Input example:

```json
{
  "diagonal": [2, 2],
  "off_diagonal": [-1]
}
```

Use rational strings for non-integer values, e.g. `"1/10"`; floating-point JSON values are rejected to avoid silently certifying rounded input.

## Certificate convention

An interval cell represents `(lower, upper]` and states the exact number of eigenvalues it contains, counted with multiplicity. A point cell represents an exactly identified rational eigenvalue. If the interval tolerance is reached while a cluster remains inseparable, the certificate reports the cluster count instead of asserting a false single-root result.

The certificate binds to the exact rational input matrix through its digest. This verifies the spectral calculation for the supplied matrix; it does not validate the scientific model from which that matrix may have originated.

## Scope and limitations

This release handles rational real symmetric tridiagonal matrices. It does not support arbitrary dense or sparse matrices, eigenvectors, complex entries, or model validation. Exact rational arithmetic can become expensive as numerators and denominators grow; no large-scale performance claim is made.

See `VALIDATION.md` for the recorded tests and independent numerical cross-checks. The full package, tests, CLI, documentation, and checked example are available in the source archive distributed with this project.
