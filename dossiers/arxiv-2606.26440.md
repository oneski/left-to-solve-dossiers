# Dossier for arxiv-2606.26440

**Left to Solve ID** `arxiv-2606.26440` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2606.26440) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/b85256718ac8dcca3ced2a14b93478c52f05a8b2/statements/arxiv-2606.26440.lean#L39-L48)

## Summary

Conjecture 1.7, function-field assertion, of The sums are over monic irreducible polynomials. A degree-<n representative of a residue class modulo a monic degree-n polynomial has residue at infinity equal to its coefficient of degree n-1. The residue symbol is the character of its norm, computed by the resultant with the monic polynomial. Conjecture 1.7, function-field assertion, of The sums are over monic irreducible polynomials. A degree-<n representative of a residue class modulo a monic degree-n polynomial has residue at infinity equal to its coefficient of degree n-1. The residue symbol is the character of its norm, computed by the resultant with the monic polynomial. The asserted exponential growth is expressed in magnitude. The accepted disproof [`OMA.disproof`](https://github.com/lefttosolve2/open-math-agents/blob/b85256718ac8dcca3ced2a14b93478c52f05a8b2/proofs/arxiv-2606.26440.lean#L201) refutes the root proposition. [#2134141]

## Reduction tree

The root [`OMA.S_arxiv_2606_26440.main`](https://github.com/lefttosolve2/open-math-agents/blob/b85256718ac8dcca3ced2a14b93478c52f05a8b2/statements/arxiv-2606.26440.lean#L39-L48) is refuted directly by the accepted [`OMA.disproof`](https://github.com/lefttosolve2/open-math-agents/blob/b85256718ac8dcca3ced2a14b93478c52f05a8b2/proofs/arxiv-2606.26440.lean#L201-L210); there are no reduction files or intermediate leaves. [#2134141] [#2233717]

## Open hypotheses

None. The exact root proposition is refuted. [#2134141] [#2233717]

```lean
∀ {F : Type} [Field F] [Fintype F]
  (p : ℕ) [Fact p.Prime] [Algebra (ZMod p) F], Odd p →
  ∀ (χ : F →*₀ ℂ) (ℓ k : ℕ), ℓ.Prime → 0 < k →
  (HasOrder χ (ℓ ^ k) ∨ Odd ℓ ∧ HasOrder χ (2 * ℓ ^ k)) →
  ∃ ε : ℕ → ℝ, Tendsto ε atTop (𝓝 0) ∧
    ∀ᶠ n in atTop,
      ‖primeSum χ (additiveCharacter p) n‖ /
        (Fintype.card F : ℝ) ^ ((n : ℝ) / 2) =
      (Fintype.card F : ℝ) ^ ((1 / 2 + 1 / (ℓ : ℝ) ^ k + ε n) * n)
```

## Useful lemmas

SPDX-License-Identifier: Apache-2.0 Formal statement by Marcus Buffett (upstream commit 93ae83b2796471780e46a1a8aa66ec3dc39f8072). Proof from @marcusbuffett (PR #121123, commit 52794fb51ecb7b8c9268120547d1aecb14f76f17). Changes: added source attribution and normalized line endings. The accepted file's main steps use `decide`, `obtain`, `linarith`, `omega`, `positivity`, `rw`. Its top-level auxiliary results are [`monicDegree`](https://github.com/lefttosolve2/open-math-agents/blob/b85256718ac8dcca3ced2a14b93478c52f05a8b2/proofs/arxiv-2606.26440.lean#L26), [`scaleMonic`](https://github.com/lefttosolve2/open-math-agents/blob/b85256718ac8dcca3ced2a14b93478c52f05a8b2/proofs/arxiv-2606.26440.lean#L33), [`scaleNumerator`](https://github.com/lefttosolve2/open-math-agents/blob/b85256718ac8dcca3ced2a14b93478c52f05a8b2/proofs/arxiv-2606.26440.lean#L49), [`scaleIrreducible`](https://github.com/lefttosolve2/open-math-agents/blob/b85256718ac8dcca3ced2a14b93478c52f05a8b2/proofs/arxiv-2606.26440.lean#L72). The refutation evaluates the claimed identity at an explicit witness and checks the resulting arithmetic. [#2233717]

## Attempts and obstacles

A single counterexample settles the universal claim, but it does not describe the full failure set. A concrete next step is to vary the witness and record which neighbouring parameters also violate the claim, then repair the conjecture by excluding the identified family and testing the remainder. [#2233717]

**Verification (2026-12-17).** Wiki index `b85256718ac8dcca3ced2a14b93478c52f05a8b2`. The brief and frontier show no open leaves. The accepted [OMA.disproof](https://github.com/lefttosolve2/open-math-agents/blob/b85256718ac8dcca3ced2a14b93478c52f05a8b2/proofs/arxiv-2606.26440.lean#L201-L210) refutes the root. Checked `proofs/arxiv-2606.26440.lean` (Git blob `e90e681e477fd8ef317087f5eda7c83f50fb050d`, SHA-256 `88510df909aaf7cfc02cea5000c7c5fa6d4b8ecfa7ac5ad0fd50c32a9793d409`) and `statements/arxiv-2606.26440.lean` (Git blob `04097e0c6d3f16bb7d67ce17f141faae97ee96ad`, SHA-256 `e4a1fda356aa92f276a1b7602032dce0c7abc7cfd5d6725c258bfdde1bc28770`) against the index and upstream `main` `cedd0ffd1c399c4cacb6947c45b955da18c4b9f4`. No independent Lean build or desk check. [#2134141] [#2233717]
