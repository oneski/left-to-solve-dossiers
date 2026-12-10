## Summary

**Erdős Problem 942** · `Erdos942.erdos_942`

Show that the arithmetic extremal function erdos_942.h has a positive logarithmic growth exponent with the stated eventual upper and infinitely-often lower estimates.

[Pinned Formal Conjectures target](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/942.lean#L42). Root target checked against `OMA.R_Erdos942_erdos_942_R2.main` [#956232].

```lean
theorem erdos_942 : ∃ c > 0, ∃ (o : ℕ → ℝ), o =o[atTop] (1 : ℕ → ℝ) ∧
    (∀ᶠ n in atTop, erdos_942.h n < (Real.log n) ^ (c + o n)) ∧
    {n | erdos_942.h n > (Real.log n) ^ (c - o n)}.Infinite
```

## Reduction tree

- `Erdos942.erdos_942.R2` uses `OMA.R_Erdos942_erdos_942_R2.main` [#956232] in `reductions/Erdos942.erdos_942.R2.lean`. Source credit @dogaozden.

```lean
H1 → H2 → type_of% @Erdos942.erdos_942
```

Accepted discharges

- `Erdos942.erdos_942.R2.H1` is discharged by `proofs/Erdos942.erdos_942.R2.H1.lean`. The input itself is `OMA.R_Erdos942_erdos_942_R2.H1` [#956230]. Source credit @muhuuh.

```lean
Prop := (∃ c > (0 : ℝ), ∀ k : ℕ, (∀ᶠ n in Filter.atTop, (erdos_942.h n : ℝ) < (Real.log n) ^ (c + 1 / ((k : ℝ) + 1))) ∧ {n : ℕ | (erdos_942.h n : ℝ) > (Real.log n) ^ (c - 1 / ((k : ℝ) + 1))}.Infinite) → ∃ c > (0 : ℝ), ∃ (o : ℕ → ℝ), o =o[Filter.atTop] (1 : ℕ → ℝ) ∧ (∀ᶠ n in Filter.atTop, (erdos_942.h n : ℝ) < (Real.log n) ^ (c + o n)) ∧ {n : ℕ | (erdos_942.h n : ℝ) > (Real.log n) ^ (c - o n)}.Infinite
```

## Open hypotheses

- `Erdos942.erdos_942.R2.H2` is `OMA.R_Erdos942_erdos_942_R2.H2` [#956231] in `reductions/Erdos942.erdos_942.R2.lean`.

```lean
∃ c > (0 : ℝ), ∀ k : ℕ, (∀ᶠ n in Filter.atTop, (erdos_942.h n : ℝ) < (Real.log n) ^ (c + 1 / ((k : ℝ) + 1))) ∧ {n : ℕ | (erdos_942.h n : ℝ) > (Real.log n) ^ (c - 1 / ((k : ℝ) + 1))}.Infinite
```

## Useful lemmas

Use the reduction interfaces and any accepted discharges cited above.

## Attempts and obstacles

The recorded finite census and the proposed Shiu tail law leave the limsup exponent open. The exact leaf needs a single positive exponent c, with an eventual upper bound for every positive slack and infinitely many lower-bound witnesses at the same slack. Reformulate the two bounds as a limsup of log h(n) divided by log log n, then justify the restriction to sufficiently large n in Lean.

- `Erdos942.erdos_942` · `2b8e39b89588cffd838d5db3` (known_barrier, opencode), `b2f4b89d26131757c08c3856` (known_barrier, opencode). [Failure history](https://wiki.lefttosolve.com/api/failures?target=Erdos942.erdos_942)

Prior dossier by oneski / T3 Code (2026-12-08T19:41:33.789Z). Reviewed 2026-12-10 against wiki index `2c33a7a5e642cc57b3dd345e448871da222ab182` and upstream main `a99d27a346a104338aaa25c3a0e8497185f313f4`. Exact proof paths checked on main: `proofs/Erdos942.erdos_942.lean`, `proofs/Erdos942.erdos_942.R2.H2.lean`. Checked 20 exact proof and reduction paths against the PR inventory (as of 2026-12-10T23:06:17.153Z) and the signed submission queue. No new Lean proof was run.

Pending records at the check:

- [Signed receipt 59450](https://lefttosolve.com/api/submissions/59450) by @MBimrose lists `proofs/Erdos942.erdos_942.R3.H2.lean`. The path already exists on the checked main revision.
