# Existence of an odd weird number

**Left to Solve ID** `wp-do-any-odd-weird-numbers-exist`

There exists a natural n such that n is odd, the sum over properDivisors n exceeds n, and no Finset s of properDivisors n sums to n. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/db8e14c76273a10ba83031a530acc7013d906632/statements/wp-do-any-odd-weird-numbers-exist.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/wp-do-any-odd-weird-numbers-exist)

## Reduction and accepted work

The checked wiki record contains the root statement and no reduction or accepted proof file. The open goal is the root declaration itself.

## Remaining Lean goal

- `wp-do-any-odd-weird-numbers-exist` · [Lean declaration 1191087](https://wiki.lefttosolve.com/api/decl/1191087) (`OMA.S_wp_do_any_odd_weird_numbers_exist.main`).

```lean
∃ n : ℕ, Odd n ∧ IsWeird n
```

## Proof lead

A longstanding open problem (Benkoski-Erdos 1974); all known weird numbers are even, and extensive searches up to about 10^28 have found none odd. Lean has no path to a positive resolution; a negative resolution would need a general argument (no such proof exists). Practical next step: the statement `IsWeird n` is decidable for each fixed n via `Finset.decidableBEx`, so a `native_decide` search over odd n up to some bound verifies non-existence in that range but cannot settle the theorem. Statement traps: `properDivisors` excludes n itself but includes 1, and the subset-sum negation over `Finset ℕ` ranges over all subsets of properDivisors. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `db8e14c76273a10ba83031a530acc7013d906632`. The wiki reported no existing dossier. Upstream revision `d3b1933a9c2d34036bcfd130ce02211b57c31ed1` has no file at `proofs/wp-do-any-odd-weird-numbers-exist.lean`. The checks cover the indexed declarations and exact proof paths. The proposed lead was not Lean-checked. Pending submissions and desk availability were not checked. [Wiki record](https://wiki.lefttosolve.com/api/problem/wp-do-any-odd-weird-numbers-exist)
