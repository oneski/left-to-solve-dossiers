# Asser's problem: is the complement of a first-order spectrum again a spectrum?

**Left to Solve ID** `asser-spectrum-complement`

The spectrum of a first-order sentence `φ` over a finite signature is the set of positive integers `n` such that `φ` has a model of size `n`. Asser (1955) asked whether the complement of every spectrum is again a spectrum. By Jones–Selman (1974), spectra are exactly the sets in `NE` with inputs in binary, so the question is equivalent to `NE = coNE`. The Lean root asserts the positive answer. A proof of the root or of its negation would settle the problem.
[Wiki problem](https://wiki.lefttosolve.com/problem/asser-spectrum-complement) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/7fb0f6d227202f1c09580199866a508570c2cd4b/statements/asser-spectrum-complement.lean#L39-L45)

## Reduction and accepted work

There is no reduction file and no proof file. The root `OMA.S_asser_spectrum_complement.main` [#3275822] is open. The statement file defines `Spec L φ` using Mathlib's `FirstOrder.Language` in universe 0. The module documentation notes that the universe restriction is harmless because signatures and models are finite. It cites Kopczyński–Tan (LMCS 2018) and the Durand–Jones–Makowsky–More survey (BSL 2012).

## Remaining Lean goal

The open leaf is `asser-spectrum-complement`, declaration [#3275822]:

```lean
∀ (L : FirstOrder.Language.{0, 0}), Finite L.Symbols → ∀ φ : L.Sentence,
  ∃ (L' : FirstOrder.Language.{0, 0}), Finite L'.Symbols ∧ ∃ ψ : L'.Sentence,
    Spec L' ψ = {n : ℕ | 0 < n ∧ n ∉ Spec L φ}
```

## Proof lead

Either direction resolves a major complexity-theoretic question (`NE` vs `coNE`), so neither is a realistic target. Feasible formal work toward the problem:
- Formalize the easy direction of Jones–Selman, that every spectrum is in `NE`. A model of size `n` has a description of size polynomial in `n`, which is exponential in `log n`.
- Prove closure facts that hold unconditionally: spectra are closed under union, intersection, and `n ↦ n + 1`. These are standard results in the survey literature, recalled here without a check.
- Prove that specific complements are spectra, for example the non-primes, since the primes are a spectrum.

None of these closes the leaf. Their value is in testing the `Spec` definition, for instance confirming that `0` is excluded on both sides as the statement intends.

## Verification

Checked 2026-12-24 against wiki index commit `7fb0f6d227202f1c09580199866a508570c2cd4b` (nearest `/api/info` snapshot, built 2026-12-25T02:44:12.340Z). Evidence: `/api/brief/asser-spectrum-complement`, `/api/problem/asser-spectrum-complement` (files: `statements/asser-spectrum-complement.lean`; 2 declarations; progress open 1, solved 0, closed false), `/api/frontier/asser-spectrum-complement` (openNeeded 1, settled false, disproved false), and declaration records `/api/decl/3275822`. Declaration URLs are pinned at `7fb0f6d227202f1c09580199866a508570c2cd4b`. `GET /api/dossier/asser-spectrum-complement` returned HTTP 404. Upstream `main` was not fetched. No Lean compilation and no `oma.sh check` were run. This file is a local draft only.
