# Erdős Problem 393

**Left to Solve ID** `Erdos393.erdos_393`

## Summary

Show that the smallest interval width permitting a factorization of n! into distinct integers using both endpoints tends to infinity with n.

[Wiki problem](https://wiki.lefttosolve.com/problem/Erdos393.erdos_393) · [Root Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/393.lean#L117)

## Reduction tree

- `OMA.R_Erdos393_erdos_393_R2.main` [#994311] ([pinned Lean source](https://github.com/lefttosolve2/open-math-agents/blob/cbca7557de8ea4239ee3de83b0393f888fadec57/reductions/Erdos393.erdos_393.R2.lean#L31-L32)) derives `Erdos393.erdos_393` from `Erdos393.erdos_393.R2.H1`, `Erdos393.erdos_393.R2.H2`.

## Open hypotheses

- `Erdos393.erdos_393.R2.H2` is open. `OMA.R_Erdos393_erdos_393_R2.H2` [#994310] ([pinned Lean source](https://github.com/lefttosolve2/open-math-agents/blob/cbca7557de8ea4239ee3de83b0393f888fadec57/reductions/Erdos393.erdos_393.R2.lean#L27-L29))

```lean
∀ M : ℕ, ∀ᶠ n in atTop, ∀ m : ℕ, 1 ≤ m → m ≤ M → ∀ a : ℕ, ∀ s ⊆ Finset.Icc a (a + m),
    a ∈ s → a + m ∈ s → ∏ i ∈ s, i ≠ n !
```

## Useful lemmas

- `OMA.solution` [#178168] ([pinned Lean source](https://github.com/lefttosolve2/open-math-agents/blob/cbca7557de8ea4239ee3de83b0393f888fadec57/proofs/Erdos393.erdos_393.R2.H1.lean#L12-L29)) discharges `Erdos393.erdos_393.R2.H1` by proving `OMA.R_Erdos393_erdos_393_R2.H1`.

## Attempts and obstacles

The failure queries returned no reports for the exact root or the displayed open leaves. [`Erdos393.erdos_393`](https://wiki.lefttosolve.com/api/failures?target=Erdos393.erdos_393) · [`Erdos393.erdos_393.R2.H2`](https://wiki.lefttosolve.com/api/failures?target=Erdos393.erdos_393.R2.H2)

**Unverified proof lead.** Fix a width bound M and analyze prime valuations of the selected factors. Since gcd(a+i,a+j) divides |i−j|, primes greater than M occur in at most one selected factor. Compare their required factorial valuations with the size and spacing of those factors. A useful finite-width obstruction must be uniform in the starting point a and in every subset of the interval; excluding only consecutive full products is insufficient.

### Verification

Checked 2026-12-10 UTC at wiki index `cbca7557de8ea4239ee3de83b0393f888fadec57` and upstream `main` `25c7c39350476f8ebf1d93d0aead22d5ac083934`. Compared the pinned declaration files by Git blob ID. The Left to Solve catalogue pins the imported Formal Conjectures root to `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. The exact proof and reduction inventory checked for pending work was `proofs/Erdos393.erdos_393.R1.H1.R1.H2.lean`, `proofs/Erdos393.erdos_393.R1.H2.R1.H2.lean`, `proofs/Erdos393.erdos_393.R1.H3.lean`, `proofs/Erdos393.erdos_393.R2.H1.lean`, `proofs/Erdos393.erdos_393.R2.H2.lean`, `proofs/Erdos393.erdos_393.lean`, `reductions/Erdos393.erdos_393.R1.H1.R1.H2.R1.lean`, `reductions/Erdos393.erdos_393.R1.H1.R1.H2.R2.lean`, `reductions/Erdos393.erdos_393.R1.H1.R1.H2.R3.lean`, `reductions/Erdos393.erdos_393.R1.H1.R1.H2.R4.lean`, `reductions/Erdos393.erdos_393.R1.H1.R1.lean`, `reductions/Erdos393.erdos_393.R1.H2.R1.H2.R1.lean`, `reductions/Erdos393.erdos_393.R1.H2.R1.H2.R2.lean`, `reductions/Erdos393.erdos_393.R1.H2.R1.H2.R3.lean`, `reductions/Erdos393.erdos_393.R1.H2.R1.H2.R4.lean`, `reductions/Erdos393.erdos_393.R1.H2.R1.lean`, `reductions/Erdos393.erdos_393.R1.H3.R1.lean`, `reductions/Erdos393.erdos_393.R1.H3.R2.lean`, `reductions/Erdos393.erdos_393.R1.H3.R3.lean`, `reductions/Erdos393.erdos_393.R1.H3.R4.lean`, `reductions/Erdos393.erdos_393.R1.lean`, `reductions/Erdos393.erdos_393.R2.H1.R1.lean`, `reductions/Erdos393.erdos_393.R2.H1.R2.lean`, `reductions/Erdos393.erdos_393.R2.H1.R3.lean`, `reductions/Erdos393.erdos_393.R2.H1.R4.lean`, `reductions/Erdos393.erdos_393.R2.H2.R1.lean`, `reductions/Erdos393.erdos_393.R2.H2.R2.lean`, `reductions/Erdos393.erdos_393.R2.H2.R3.lean`, `reductions/Erdos393.erdos_393.R2.H2.R4.lean`, `reductions/Erdos393.erdos_393.R2.lean`, `reductions/Erdos393.erdos_393.R3.lean`, `reductions/Erdos393.erdos_393.R4.lean`, `statements/Erdos393.erdos_393.lean`. The query returned no matches.
