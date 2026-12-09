# Asymptotics for twisted sums of quartic Gauss sums over Gaussian primes

**Left to Solve ID** `arxiv-2306.11875`

States Conjecture 1.2 of David-Dunn-Hamieh-Lin (arXiv:2306.11875): for each primary residue class beta mod 4 (beta = 1 or beta = 1 + (1+i)^3) there is a nonzero constant b such that for every angular index ell, the twisted sum over Gaussian primes c with N(c) <= X of normalized quartic Gauss sums times (bar c / |c|)^ell times log N(c) equals a main term (b*X^{3/4} at ell=0, -bar b*X^{3/4} at ell=1, else 0) with error O(X^{1/2+epsilon}). [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/8558497d2b38e06aa2bb677315152456cd50dd7a/statements/arxiv-2306.11875.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2306.11875)

## Reduction and accepted work

The checked wiki record contains the root statement and no reduction or accepted proof file. The open goal is the root declaration itself.

## Remaining Lean goal

- `arxiv-2306.11875` · [Lean declaration 1069559](https://wiki.lefttosolve.com/api/decl/1069559) (`OMA.S_arxiv_2306_11875.main`).

```lean
∀ beta : GaussianInt, (beta = 1 ∨ beta = 1 + (1 + gaussianI) ^ 3) → ∃ b : ℂ, b ≠ 0 ∧ ∀ (ε : ℝ), 0 < ε → ∀ (ell : ℤ), (fun X : ℝ => twistedSum beta ell X - mainTerm b ell X) =O[atTop] (fun X : ℝ => X ^ (1 / 2 + ε))
```

## Proof lead

The key step is Heath-Brown's cubic/quartic large sieve adapted to Gaussian integers (Diaconu-Pasol, Hoffstein) to control the metaplectic L-function at s=3/4. In Lean, begin by proving the trivial ell cases (ell not in {0,1}) where cancellation in `quarticSymbol` across the four roots of unity forces the sum to O(X^{1/2+epsilon}); the two linked cases need the residual pole of the Kubota Eisenstein series. Watch the `quarticSymbol` definition: it sums `if c ∣ d^((N(c)-1)/4) - u then u else 0` over four roots of unity, so only primes with N(c) ≡ 1 mod 4 contribute nonzero values. A finite computation cannot help since the bound is asymptotic; this is a full research-level conjecture. This is an unverified research lead.

## Verification

Checked 2026-12-08 against wiki index `8558497d2b38e06aa2bb677315152456cd50dd7a`. The wiki reported no existing dossier. Upstream revision `d99be8a3b5ab3290c57997f6f5548c7e7b83211e` has no file at `proofs/arxiv-2306.11875.lean`. The checks cover the indexed declarations and exact proof paths. The proposed lead was not Lean-checked. Pending submissions and desk availability were not checked. [Wiki record](https://wiki.lefttosolve.com/api/problem/arxiv-2306.11875)
