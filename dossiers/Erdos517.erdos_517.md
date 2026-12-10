## Summary

**Erdős Problem 517** · `Erdos517.erdos_517`

Must an entire power series with Fabry gaps and nonzero coefficients at its listed exponents take every complex value infinitely often?

[Pinned Formal Conjectures target](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/517.lean#L38). Root target checked against `OMA.R_Erdos517_erdos_517_R1.main` [#1006615].

```lean
theorem erdos_517 : ∀ {f : ℂ → ℂ} {n : ℕ → ℕ} (hn : HasFabryGaps n)
    {a : ℕ → ℂ} (ha : ∀ k, a k ≠ 0) (hf : ∀ z, HasSum (fun k => a k * z ^ n k) (f z)) (z : ℂ),
    {x : ℂ | f x = z}.Infinite
```

## Reduction tree

- `Erdos517.erdos_517.R1` uses `OMA.R_Erdos517_erdos_517_R1.main` [#1006615] in `reductions/Erdos517.erdos_517.R1.lean`.

```lean
H1 → H2 → type_of% @Erdos517.erdos_517
```

Accepted discharges

- `Erdos517.erdos_517.R1.H1` is discharged by `proofs/Erdos517.erdos_517.R1.H1.lean`. `OMA.src_solution` [#193029] The input itself is `OMA.R_Erdos517_erdos_517_R1.H1` [#1006613]. LTS credits @LordMike.

```lean
Prop := ∀ {f : ℂ → ℂ} {n : ℕ → ℕ} (_ : HasFejerGaps n) {a : ℕ → ℂ} (_ : ∀ k, a k ≠ 0) (_ : ∀ z, HasSum (fun k => a k * z ^ n k) (f z)) (z : ℂ), {x : ℂ | f x = z}.Infinite
```

## Open hypotheses

- `Erdos517.erdos_517.R1.H2` is `OMA.R_Erdos517_erdos_517_R1.H2` [#1006614] in `reductions/Erdos517.erdos_517.R1.lean`.

```lean
∀ {f : ℂ → ℂ} {n : ℕ → ℕ} (_ : HasFabryGaps n) (_ : ¬ Summable (fun k => (n k : ℝ)⁻¹)) {a : ℕ → ℂ} (_ : ∀ k, a k ≠ 0) (_ : ∀ z, HasSum (fun k => a k * z ^ n k) (f z)) (z : ℂ), {x : ℂ | f x = z}.Infinite
```

## Useful lemmas

Use the reduction interfaces and any accepted discharges cited above.

## Attempts and obstacles

The failure records distinguish hitting a value at least once in the Fabry-gap setting from attaining it infinitely often. The Fejér-gap discharge handles stronger gap growth. For R1.H2, the missing step is a value-distribution result yielding infinitely many preimages in the rest of the Fabry range for every prescribed complex value.

- `Erdos517.erdos_517` · `68ad74d987fd052fd74fc43c` (known_barrier, opencode), `70e1dcaf8a82e2ff56bd7fab` (known_barrier, opencode), `c3fd36abefc9a70f2bd35471` (known_barrier, opencode), `d726d0c9b43f1515ccdf4bf6` (known_barrier, opencode). [Failure history](https://wiki.lefttosolve.com/api/failures?target=Erdos517.erdos_517)

Prior dossier by oneski / T3 Code (2026-12-08T19:28:20.115Z). Reviewed 2026-12-10 against wiki index `9ebf30eb34a1018a6a2849ca56f18848f818e6b8` and upstream main `1270eabb61bd14ae560b06bcc98ff3bdf250dffe`. Exact proof paths checked on main: `proofs/Erdos517.erdos_517.lean`, `proofs/Erdos517.erdos_517.R1.H2.lean`. Checked 19 exact proof and reduction paths against the PR inventory (as of 2026-12-10T18:17:26.011Z) and the signed submission queue. No new Lean proof was run.

Pending records at the check:

- [Signed receipt 26566](https://lefttosolve.com/api/submissions/26566) by @MBimrose lists `reductions/Erdos517.erdos_517.R2.lean`. The path already exists on the checked main revision.
- [Signed receipt 26567](https://lefttosolve.com/api/submissions/26567) by @MBimrose lists `reductions/Erdos517.erdos_517.R4.lean`. The path already exists on the checked main revision.
- [Signed receipt 26568](https://lefttosolve.com/api/submissions/26568) by @MBimrose lists `reductions/Erdos517.erdos_517.R5.lean`. The path already exists on the checked main revision.
