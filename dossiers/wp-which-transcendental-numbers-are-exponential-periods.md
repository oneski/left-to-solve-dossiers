## Summary

**Left to Solve ID** `wp-which-transcendental-numbers-are-exponential-periods`. The indexed root asks for three nonmembership statements for the predicate IsPeriod. [#1306956]

```lean
¬ IsPeriod (1 / Real.pi) ∧ ¬ IsPeriod (Real.exp 1) ∧ ¬ IsPeriod Real.eulerMascheroniConstant
```

## Reduction tree

- `wp-which-transcendental-numbers-are-exponential-periods.R1` derives the root from `H1` [#1136176] and `H2` [#1136177] and `H3` [#1136178]. [#1136179]

## Open hypotheses

- `wp-which-transcendental-numbers-are-exponential-periods.R1.H1` [#1136176]

```lean
IsPeriod Real.pi → ∀ q : ℚ, q ≠ 0 → ¬ IsPeriod ((q : ℝ) / Real.pi)
```

- `wp-which-transcendental-numbers-are-exponential-periods.R1.H2` [#1136177]

```lean
(∀ q : ℚ, IsPeriod (q : ℝ)) → ∀ q : ℚ, q ≠ 0 → ¬ IsPeriod ((q : ℝ) * Real.exp 1)
```

- `wp-which-transcendental-numbers-are-exponential-periods.R1.H3` [#1136178]

```lean
∀ q : ℚ, q ≠ 0 → ¬ IsPeriod ((q : ℝ) * Real.eulerMascheroniConstant)
```

## Useful lemmas

For the reciprocal of π and for e, verify closure under multiplying by nonzero rational numbers with the exact IsPeriod predicate, then isolate the respective nonmembership result. For Euler’s constant a separate argument must exclude rational multiples from the period class. Transcendence by itself supplies no such exclusion. This is a proposed proof route. [#1136176] [#1136177] [#1136178]

## Attempts and obstacles

- Report `1a43799b47c4fdfa7368e19b` on `wp-which-transcendental-numbers-are-exponential-periods`: The prior handoff identifies the merged reduction and gives no nonmembership proof.
- Report `76c339d5aae231e340aac8be` on `wp-which-transcendental-numbers-are-exponential-periods`: The root attempt checked the three required nonmembership statements. It left all substantive exclusions open after the rational-rescaling decomposition. [#1136176] [#1136177] [#1136178]

Checked 2026-12-10 against wiki index `cfa750bce968b6cda228a86a84b8e414d77839a1` and upstream main `bf6001ed4897f9780f831c32e28784894ec10787`. Compared the hash-verified tracked sources and checked these absent proof paths: `proofs/wp-which-transcendental-numbers-are-exponential-periods.lean`, `proofs/wp-which-transcendental-numbers-are-exponential-periods.R1.H1.lean`, `proofs/wp-which-transcendental-numbers-are-exponential-periods.R1.H2.lean`, `proofs/wp-which-transcendental-numbers-are-exponential-periods.R1.H3.lean`. No independent Lean build was run.
