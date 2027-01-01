# Strong Numerical Cramér Inequality

**Left to Solve ID** `CramerConjecture.cramer_conjecture.variants.strict_bound`

The strict numerical Cramér bound requires a prime gap below the square of the natural logarithm of the lower prime from the stated index onward. [Statement in brief](https://wiki.lefttosolve.com/api/brief/CramerConjecture.cramer_conjecture.variants.strict_bound) · [‘Conditional theorem’](https://github.com/lefttosolve2/open-math-agents/blob/963aad8589832858a3dd3d7156857536303e47b8/reductions/CramerConjecture.cramer_conjecture.variants.strict_bound.R1.lean#L21-L25) [#841141] · [Wiki problem](https://wiki.lefttosolve.com/api/problem/CramerConjecture.cramer_conjecture.variants.strict_bound)

## Reduction and accepted work

- [‘CramerConjecture.cramer_conjecture.variants.strict_bound.R1’](https://github.com/lefttosolve2/open-math-agents/blob/963aad8589832858a3dd3d7156857536303e47b8/reductions/CramerConjecture.cramer_conjecture.variants.strict_bound.R1.lean#L21-L25) [#841141] derives `CramerConjecture.cramer_conjecture.variants.strict_bound` conditionally on `H1 → H2 `. Strong numerical Cramér inequality: split off the first indices
  - [‘CramerConjecture.cramer_conjecture.variants.strict_bound.R1.H1’](https://github.com/lefttosolve2/open-math-agents/blob/963aad8589832858a3dd3d7156857536303e47b8/proofs/CramerConjecture.cramer_conjecture.variants.strict_bound.R1.H1.lean#L55-L105) [#2413741] supplies the input `∀ n : ℕ, 4 ≤ n → n < 50 → CramerConjecture.cramerRatio n < 1`.
- [‘CramerConjecture.cramer_conjecture.variants.strict_bound.R1.H2.R1’](https://github.com/lefttosolve2/open-math-agents/blob/963aad8589832858a3dd3d7156857536303e47b8/reductions/CramerConjecture.cramer_conjecture.variants.strict_bound.R1.H2.R1.lean#L28-L29) [#841138] derives `CramerConjecture.cramer_conjecture.variants.strict_bound.R1.H2` conditionally on `H1 → H2 → OMA.R_CramerConjecture_cramer_conjecture_variants_strict_bound_R1.H2`. Division-Free Prime-Gap Reduction of Cramér's Strict Bound (`CramerConjecture`)
  - [‘CramerConjecture.cramer_conjecture.variants.strict_bound.R1.H2.R1.H1’](https://github.com/lefttosolve2/open-math-agents/blob/963aad8589832858a3dd3d7156857536303e47b8/proofs/CramerConjecture.cramer_conjecture.variants.strict_bound.R1.H2.R1.H1.lean#L3-L15) [#19225] supplies the input `(∀ n : ℕ, 50 ≤ n → (Nat.nth Nat.Prime (n + 1) : ℝ) < (Nat.nth Nat.Prime n : ℝ) + (Real.log (Nat.nth Nat.Prime n : ℝ)) ^ 2) → (∀ n : ℕ, 50 ≤ n → CramerConjecture.cramerRatio n < 1)`.

## Remaining Lean goal

**`CramerConjecture.cramer_conjecture.variants.strict_bound.R1.H2.R1.H2`** · [‘OMA.R_CramerConjecture_cramer_conjecture_variants_strict_bound_R1_H2_R1.H2’](https://github.com/lefttosolve2/open-math-agents/blob/963aad8589832858a3dd3d7156857536303e47b8/reductions/CramerConjecture.cramer_conjecture.variants.strict_bound.R1.H2.R1.lean#L23-L26) [#841137]

```lean
∀ n : ℕ, 50 ≤ n → (Nat.nth Nat.Prime (n + 1) : ℝ) < (Nat.nth Nat.Prime n : ℝ) + (Real.log (Nat.nth Nat.Prime n : ℝ)) ^ 2
```

## Proof lead

For `CramerConjecture.cramer_conjecture.variants.strict_bound.R1.H2.R1.H2`, set p to the zero-indexed nth prime and reduce the next-prime inequality to a prime in the open interval ending at p+log²p. For bounded indices certify strictness by rational lower bounds on the logarithm. A uniform short-interval argument remains open. This proposal has not been checked in Lean. [#841137]

## Verification

Checked 2026-12-31 at wiki index `963aad8589832858a3dd3d7156857536303e47b8` against the public dossier, brief, frontier and linked declaration records. The route lists 1 required open inputs. Evidence comes from the index, without a separate upstream checkout or proof replay.
