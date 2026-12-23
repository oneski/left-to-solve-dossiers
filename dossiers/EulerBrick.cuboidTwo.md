## Summary

The reduction isolates two possible small-degree factors of the displayed monic quintic. [#2938206]

## Reduction tree

H1 turns irreducibility into CuboidTwoFor. The reduction handles a linear divisor by evaluating at its root and passes a monic quadratic divisor directly to H3. [#2938206] [#2938200]

## Open hypotheses

**EulerBrick.cuboidTwo.R1.H2** [#2938201]

```lean
∀ a b : ℕ, a.Coprime b → 0 < a → 0 < b → a ≠ b → ∀ r : ℤ, r ^ 5 + ((2 * b ^ 2 + a ^ 2) * (3 * b ^ 2 - 2 * a ^ 2) : ℤ) * r ^ 4 + (b ^ 8 + 10 * a ^ 2 * b ^ 6 + 4 * a ^ 4 * b ^ 4 - 14 * a ^ 6 * b ^ 2 + a ^ 8 : ℤ) * r ^ 3 - (a ^ 2 * b ^ 2 * (b ^ 8 - 14 * a ^ 2 * b ^ 6 + 4 * a ^ 4 * b ^ 4 + 10 * a ^ 6 * b ^ 2 + a ^ 8) : ℤ) * r ^ 2 - (a ^ 6 * b ^ 6 * (b ^ 2 + 2 * a ^ 2) * (-2 * b ^ 2 + 3 * a ^ 2) : ℤ) * r - (b ^ 10 * a ^ 10 : ℤ) ≠ 0
```

**EulerBrick.cuboidTwo.R1.H3** [#2938202]

```lean
∀ a b : ℕ, a.Coprime b → 0 < a → 0 < b → a ≠ b → ∀ p : ℤ[X], p.Monic → p.natDegree = 2 → ¬ p ∣ (X ^ 5 + C (((2 * b ^ 2 + a ^ 2) * (3 * b ^ 2 - 2 * a ^ 2) : ℤ)) * X ^ 4 + C ((b ^ 8 + 10 * a ^ 2 * b ^ 6 + 4 * a ^ 4 * b ^ 4 - 14 * a ^ 6 * b ^ 2 + a ^ 8 : ℤ)) * X ^ 3 - C ((a ^ 2 * b ^ 2 * (b ^ 8 - 14 * a ^ 2 * b ^ 6 + 4 * a ^ 4 * b ^ 4 + 10 * a ^ 6 * b ^ 2 + a ^ 8) : ℤ)) * X ^ 2 - C ((a ^ 6 * b ^ 6 * (b ^ 2 + 2 * a ^ 2) * (-2 * b ^ 2 + 3 * a ^ 2) : ℤ)) * X - C ((b ^ 10 * a ^ 10 : ℤ)) : ℤ[X])
```

## Useful lemmas

Accepted proof files for [EulerBrick.cuboidTwo.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/8824649b30c0d17088b5efd16199a0f5dfe11be3/proofs/EulerBrick.cuboidTwo.R1.H1.lean). [#2938200]

## Attempts and obstacles

The public failure list was empty at review. For H2 first constrain any integer root by divisibility of the constant term. For H3 reduce the quintic modulo a generic monic quadratic and equate both remainder coefficients to zero. The coprimality and distinctness assumptions must survive both arguments. [#2938201] [#2938202]
