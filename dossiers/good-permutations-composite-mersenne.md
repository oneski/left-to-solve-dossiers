# Do only Mersenne primes have good permutations?

**Left to Solve ID** `good-permutations-composite-mersenne`

For odd `n > 1`, a permutation of `{1, …, n}` is good when every proper consecutive block of length at least 2 has non-integer average. The conjecture, stated as a biconditional, is that a good permutation exists if and only if `n` is a Mersenne prime.

[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/3d785b59e5a4c47d7367f0f2351f300bf340549e/statements/good-permutations-composite-mersenne.lean#L53-L56) · [Wiki problem](https://wiki.lefttosolve.com/problem/good-permutations-composite-mersenne) · [Wiki declaration](https://wiki.lefttosolve.com/api/decl/3231726)

## Reduction and accepted work

Indexed files: only `statements/good-permutations-composite-mersenne.lean`. No reduction and no accepted proof. Frontier: `openNeeded=1`, `ready=0`, `reduced=False`. The module documentation records that for every Mersenne prime `p = 2^m - 1` the permutation `1, p-1, p, p-3, p-2, …, 2, 3` is good, and that a search for odd `n ≤ 41` found good permutations only for `n = 3, 7, 31`. It also cites MathOverflow answers claiming that a good permutation forces `n = 2^m - 1` and that the displayed permutation is good exactly when that `n` is prime. Those published claims are not indexed as Lean proofs.

`OMA.S_good_permutations_composite_mersenne.main` [#3231726] is open. The hypotheses `Odd n` and `1 < n` are required: even `n` can have good permutations, and `n = 1, 2` have no proper blocks of length at least 2.

## Remaining Lean goal

The only open leaf is the root:

```lean
∀ n : ℕ, Odd n → 1 < n → ((∃ a : ℕ → ℕ, IsGoodPerm n a) ↔ (n.Prime ∧ ∃ m : ℕ, n = mersenne m))
```

A permutation is encoded as `Set.BijOn a (Set.Icc 1 n) (Set.Icc 1 n)`. A proper block is given by positions `1 ≤ s ≤ e ≤ n` of length `e - s + 1 ≤ n - 1`, and non-integer average means that the length does not divide the block sum as natural numbers. The leaf is `ready=false`.

## Proof lead

Split the biconditional. The forward construction is to formalize that `1, n-1, n, n-3, n-2, …, 2, 3` is a good permutation whenever `n = 2^m - 1` is prime, after unfolding `IsGoodPerm` and `mersenne`. The reverse direction has two published steps that still need Lean proofs: a good permutation forces `n = 2^m - 1`, and if that Mersenne number is composite then no good permutation exists. The remaining catalogue gap, after those two steps, is the composite Mersenne case. Keep the oddness and `n > 1` binders. This lead is unverified; the numerical search through `n ≤ 41` was not re-run in Lean.

## Verification

Checked 2026-12-23 against wiki index `f7239b762482fd2a64e09494420a69cd03eea23d` (built `2026-12-24T02:52:21.687Z`). Upstream commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. Declaration URL pointed at blob `3d785b59e5a4c47d7367f0f2351f300bf340549e`. Indexed files: `statements/good-permutations-composite-mersenne.lean`. `GET /api/dossier/good-permutations-composite-mersenne` returned HTTP 404. Failure reports: 0. No Lean compilation and no `oma.sh check`. This file is a local draft only.
