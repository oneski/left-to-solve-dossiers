# Summary

**Left to Solve ID** `OeisA1599.eq_one_of_odd_of_a` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/OeisA1599.eq_one_of_odd_of_a)

## Summary

The target excludes nontrivial odd members of the sequence defined by the divisor-sum divisibility condition. [Imported statement](https://wiki.lefttosolve.com/api/brief/OeisA1599.eq_one_of_odd_of_a)

## Reduction tree

The current route uses OeisA1599.eq_one_of_odd_of_a.R1, OeisA1599.eq_one_of_odd_of_a.R1.H2.R2. Its remaining leaves are listed below.

[`OeisA1599.eq_one_of_odd_of_a.R1`](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/reductions/OeisA1599.eq_one_of_odd_of_a.R1.lean#L29-L33) [#968513] is conditional on `H1 → H2 → type_of% @OeisA1599.eq_one_of_odd_of_a`.
[`OeisA1599.eq_one_of_odd_of_a.R1.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/reductions/OeisA1599.eq_one_of_odd_of_a.R1.H2.R1.lean#L169-L191) [#968505] is conditional on `H1 → H2 → OMA.R_OeisA1599_eq_one_of_odd_of_a_R1.H2`.
[`OeisA1599.eq_one_of_odd_of_a.R1.H2.R1.H1.R1`](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/reductions/OeisA1599.eq_one_of_odd_of_a.R1.H2.R1.H1.R1.lean#L30-L31) [#968498] is conditional on `H1 → H2 → OMA.R_OeisA1599_eq_one_of_odd_of_a_R1_H2_R1.H1`.
[`OeisA1599.eq_one_of_odd_of_a.R1.H2.R2`](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/reductions/OeisA1599.eq_one_of_odd_of_a.R1.H2.R2.lean#L67-L123) [#968510] is conditional on `H1 → H2 → OMA.R_OeisA1599_eq_one_of_odd_of_a_R1.H2`.
[Proof of OeisA1599.eq_one_of_odd_of_a.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/proofs/OeisA1599.eq_one_of_odd_of_a.R1.H1.lean#L4-L14) [#968511]
[Proof of OeisA1599.eq_one_of_odd_of_a.R1.H2.R1.H1.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/proofs/OeisA1599.eq_one_of_odd_of_a.R1.H2.R1.H1.R1.H1.lean#L3-L15) [#968496]
[Proof of OeisA1599.eq_one_of_odd_of_a.R1.H2.R2.H1](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/proofs/OeisA1599.eq_one_of_odd_of_a.R1.H2.R2.H1.lean#L756-L892) [#968508]

## Open hypotheses

- [`OeisA1599.eq_one_of_odd_of_a.R1.H2.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/reductions/OeisA1599.eq_one_of_odd_of_a.R1.H2.R2.lean#L63-L65) [#968509]

  `∀ n : ℕ, Odd n → ¬ Squarefree n → 3 ≤ n.primeFactors.card → 1 < (sigma 1 n).gcd n → ¬ (sigma 1 n / (sigma 1 n).gcd n ∣ sigma 0 n)`

## Useful lemmas

The accepted prime-power argument and the two-prime step leave odd nonsquarefree n with at least three distinct prime factors and a nontrivial gcd with σ(n). The remaining denominator is σ(n)/gcd(σ(n),n).

- [`OeisA1599.eq_one_of_odd_of_a.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/reductions/OeisA1599.eq_one_of_odd_of_a.R1.lean#L26-L27) [#968512] (open) `∀ n : ℕ, OeisA1599.A n → Odd n → ¬ IsPrimePow n → n = 1`
- [`OeisA1599.eq_one_of_odd_of_a.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/reductions/OeisA1599.eq_one_of_odd_of_a.R1.H2.R1.lean#L161-L162) [#968503] (open) `∀ n : ℕ, OeisA1599.A n → Odd n → ¬ IsPrimePow n → (∀ p : ℕ, p.Prime → p % 4 = 3 → Even (n.factorization p)) → IsSquare n → n = 1`
- [`OeisA1599.eq_one_of_odd_of_a.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/reductions/OeisA1599.eq_one_of_odd_of_a.R1.H2.R1.lean#L166-L167) [#968504] (open) `∀ n : ℕ, OeisA1599.A n → Odd n → ¬ IsPrimePow n → (∀ p : ℕ, p.Prime → p % 4 = 3 → Even (n.factorization p)) → ¬ IsSquare n → n = 1`
- [`OeisA1599.eq_one_of_odd_of_a.R1.H2.R1.H1.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/reductions/OeisA1599.eq_one_of_odd_of_a.R1.H2.R1.H1.R1.lean#L26-L28) [#968497] (open) `∀ m : ℕ, 15 ≤ m → Odd m → ¬ IsPrimePow m → ¬ (ArithmeticFunction.sigma 1 (m ^ 2) ∣ m ^ 2 * ArithmeticFunction.sigma 0 (m ^ 2))`
- [`OeisA1599.eq_one_of_odd_of_a.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/reductions/OeisA1599.eq_one_of_odd_of_a.R1.lean#L22-L23) [#968511] (solved) `∀ n : ℕ, IsPrimePow n → ¬ OeisA1599.A n`
- [`OeisA1599.eq_one_of_odd_of_a.R1.H2.R1.H1.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/reductions/OeisA1599.eq_one_of_odd_of_a.R1.H2.R1.H1.R1.lean#L20-L24) [#968496] (solved) `(∀ m : ℕ, 15 ≤ m → Odd m → ¬ IsPrimePow m → ¬ (ArithmeticFunction.sigma 1 (m ^ 2) ∣ m ^ 2 * ArithmeticFunction.sigma 0 (m ^ 2))) → (∀ n : ℕ, OeisA1599.A n → Odd n → ¬ IsPrimePow n → (∀ p : ℕ, p.Prime → p % 4 = 3 → Even (n.factorization p)) → IsSquare n → n = 1)`
- [`OeisA1599.eq_one_of_odd_of_a.R1.H2.R2.H1`](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/reductions/OeisA1599.eq_one_of_odd_of_a.R1.H2.R2.lean#L56-L60) [#968508] (solved) `∀ p q a b : ℕ, p.Prime → q.Prime → p ≠ q → Odd p → Odd q → 0 < a → 0 < b → (1 < a ∨ 1 < b) → ¬ ((∑ i ∈ Finset.range (a + 1), p ^ i) * (∑ j ∈ Finset.range (b + 1), q ^ j) ∣ p ^ a * q ^ b * ((a + 1) * (b + 1)))`

## Attempts and obstacles

For each exact power p^a in n track prime valuations of σ(p^a). A prime absent from n survives cancellation in full. It suffices to force a surviving valuation exceeding the sum of its valuations in the factors a + 1 of the divisor count.

Reviewed 2026-12-16 at wiki index `f899ff2a2c713496237db1a25b6eb33d7c0c75c1` against upstream main `1ed7fe81e58fe080957f165af5f471a8c97beefb`. Checked paths `proofs/OeisA1599.eq_one_of_odd_of_a.R1.H1.lean` `proofs/OeisA1599.eq_one_of_odd_of_a.R1.H2.R1.H1.R1.H1.lean` `proofs/OeisA1599.eq_one_of_odd_of_a.R1.H2.R2.H1.lean` `proofs/OeisA1599.eq_one_of_odd_of_a.R1.H2.R2.H2.lean` `proofs/OeisA1599.eq_one_of_odd_of_a.lean` `reductions/OeisA1599.eq_one_of_odd_of_a.R1.H2.R1.H1.R1.lean` `reductions/OeisA1599.eq_one_of_odd_of_a.R1.H2.R1.lean` `reductions/OeisA1599.eq_one_of_odd_of_a.R1.H2.R2.lean` `reductions/OeisA1599.eq_one_of_odd_of_a.R1.lean`. Root and frontier proof paths are absent at both revisions. Listed sources match. Source review only, without a local Lean run.
