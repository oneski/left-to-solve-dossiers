# Conjecture (Amdeberhan-Medina-Moll, 2008).

**Left to Solve ID** `Arxiv.2607.05739.tan_arctan_sum_not_integer`

## Summary

For every natural n at least five, the tangent of the sum of the first n arctangents is conjectured to be nonintegral. [Pinned root](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Arxiv/2607.05739/TanArctanSum.lean#L67) [Wiki problem](https://wiki.lefttosolve.com/api/problem/Arxiv.2607.05739.tan_arctan_sum_not_integer)

```lean
theorem tan_arctan_sum_not_integer :
    ∀ n : ℕ, 5 ≤ n → ¬ IsIntegerValue n
```

## Reduction tree

- `Arxiv.2607.05739.tan_arctan_sum_not_integer.R2` derives `Arxiv.2607.05739.tan_arctan_sum_not_integer` from its inputs. [#833895] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/Arxiv.2607.05739.tan_arctan_sum_not_integer.R2.lean#L1352-L1376)
  - The index marks `Arxiv.2607.05739.tan_arctan_sum_not_integer.R2.H1` solved. [#833892] [Indexed input](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/Arxiv.2607.05739.tan_arctan_sum_not_integer.R2.lean#L1319-L1320)

## Open hypotheses

[Current frontier](https://wiki.lefttosolve.com/api/frontier/Arxiv.2607.05739.tan_arctan_sum_not_integer)

- `Arxiv.2607.05739.tan_arctan_sum_not_integer.R2.H2` is indexed open. [#833893] [Exact Lean goal](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/Arxiv.2607.05739.tan_arctan_sum_not_integer.R2.lean#L1328-L1338) At most one explicitly defined integer per fourfold interval can remain.
A surviving integer quotient must pass every signed prime-power test.

```lean
∀ j : ℕ, 32≤j → let N := 4^j let C := (Ico N (4*N)).filter (fun n : ℕ => 8*(n:ℤ)*|A n| ≤ |B n|) ∀ hC : C.Nonempty, let n := C.max' hC ∀ m : ℤ, 2^(n/8) ≤ m.natAbs → (∀ (p e d : ℕ) (u : ℤ), p.Prime → 0<d → (p:ℤ)^(e+d) ∣ 1+u^2 → (p:ℤ)^(e+d) ∣ (∏ k ∈ Icc 1 n, (1+u*(k:ℤ))) → (¬ (p:ℤ)^(e+1) ∣ (∏ k ∈ Icc 1 n, (1-u*(k:ℤ)))) → (p:ℤ)^d ∣ m-u) → B n ≠ A n*m
```

## Useful lemmas

The linked reduction declarations give the exact interfaces for the proof route.

## Attempts and obstacles

- 2026-12-09 known barrier. The reported first-return strategy did not yield an unbounded mechanism. The report distinguishes finite-range results from the general target. [Failure history](https://wiki.lefttosolve.com/api/failures?target=Arxiv.2607.05739.tan_arctan_sum_not_integer)

### Proof lead

Expand the Gaussian-integer product that defines A and B, and try to separate the p-adic valuations of the two signed products in H2. The result needs a contradiction for the selected maximum in each dyadic block, using the congruences for m-u as well as the absolute-value bound. This is a proposed approach.

### Verification

Checked 2026-12-09 against wiki index `2833412018b05ee918168e6fb62de938663c18a3` and upstream main `b04b7a8b1b564f8146e6bd8e199099665e9dc611`. The root and displayed frontier proof paths were absent on that main revision: `proofs/Arxiv.2607.05739.tan_arctan_sum_not_integer.lean`, `proofs/Arxiv.2607.05739.tan_arctan_sum_not_integer.R2.H2.lean`. The exact goals were checked against their Lean declaration records. No new Lean proof or computation was run.
