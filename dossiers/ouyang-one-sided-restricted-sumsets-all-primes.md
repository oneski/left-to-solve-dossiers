# Ouyang's one-sided restricted sumset conjecture, for every prime

**Left to Solve ID** `ouyang-one-sided-restricted-sumsets-all-primes`

Let `p` be prime and let `A, B ⊆ 𝔽_p` be nonempty with `|B| ≤ |A|` and `|A| + 2|B| ≤ p`. For every function `f : B → A`, the restricted sumset of sums `a + b` with `a ≠ f(b)` should have size at least `|A| + |B| - 3`.

[Wiki problem](https://wiki.lefttosolve.com/problem/ouyang-one-sided-restricted-sumsets-all-primes) · [statement `OMA.S_ouyang_one_sided_restricted_sumsets_all_primes.main`](https://github.com/lefttosolve2/open-math-agents/blob/f7239b762482fd2a64e09494420a69cd03eea23d/statements/ouyang-one-sided-restricted-sumsets-all-primes.lean#L52-L56) [#3218770] · Ouyang, Mathematika 71 (2025), Conjecture 1.13, [doi:10.1112/mtk.70045](https://doi.org/10.1112/mtk.70045)

Indexed Lean statement:

```lean
∀ p : ℕ, p.Prime → ∀ A B : Finset (ZMod p), A.Nonempty → B.Nonempty → B.card ≤ A.card → A.card + 2 * B.card ≤ p → ∀ f : B → A, (A.card : ℤ) + B.card - 3 ≤ ((restrictedSumset A B f).card : ℤ)
```

The bound is computed in `ℤ`, so there is no truncated subtraction. The nonempty hypotheses exclude the degenerate empty-`B` counterexample recorded in the catalogue. The source poses a conjecture; `main` asserts the bound for every prime, so a counterexample would disprove the root.

## Reduction and accepted work

The wiki index lists one statement file and 2 declarations: `restrictedSumset` and the open root. Progress is open 1, solved 0, closed false. There is no reduction file and no accepted proof.

The frontier cheapest path is the root itself, declaration [#3218770], `ready=false`, `claim=null`. No reuse candidate is listed.

## Remaining Lean goal

Open leaf **`ouyang-one-sided-restricted-sumsets-all-primes`**: [#3218770], indexed `open`.

The obligation is the displayed inequality for every prime, every admissible pair of nonempty finsets, and every choice function `f`. The forbidden pairs are exactly `(f b, b)`.

No `oma.sh check` was performed.

## Proof lead

Attack the open root by the Cauchy–Davenport / Vosper method adapted to one forbidden partner per element of `B`. For fixed `b`, the allowed summands from `A` are `A \ {f b}`, so each slice has size `|A|-1` unless `f b ∉ A`, which cannot happen. Compare `|A +_R B|` with the unrestricted sumset `|A+B|` and bound the loss caused by deleting one pair per `b`.

The numerical target `|A|+|B|-3` is three less than the Cauchy–Davenport prediction `|A|+|B|-1` in the prime field, so the proof has to show that the one-sided restriction loses at most two elements under `|A|+2|B| ≤ p`. Small cases `|B| = 1` and arithmetic progressions are the first checks; a counterexample search for small `p` would also settle the conjecture negatively if one exists.

Ouyang's paper proves related restricted-sumset bounds; this draft did not check whether Conjecture 1.13 is proved for every prime in arXiv:2503.09121v3. The lead is unverified.

## Verification

Checked 2026-12-23. Wiki index commit `f7239b762482fd2a64e09494420a69cd03eea23d`, index build `2026-12-24T02:52:21.687Z`. `GET /api/brief/ouyang-one-sided-restricted-sumsets-all-primes` HTTP 200; `GET /api/problem/ouyang-one-sided-restricted-sumsets-all-primes` HTTP 200; `GET /api/frontier/ouyang-one-sided-restricted-sumsets-all-primes` HTTP 200; `GET /api/dossier/ouyang-one-sided-restricted-sumsets-all-primes` HTTP 404; `GET /api/failures?target=ouyang-one-sided-restricted-sumsets-all-primes` HTTP 200 with 0 reports. Indexed file: `statements/ouyang-one-sided-restricted-sumsets-all-primes.lean`. No proof file is listed. Full upstream `main` was not independently listed. No Lean compilation and no `oma.sh check` were performed. This file is a local draft only.
