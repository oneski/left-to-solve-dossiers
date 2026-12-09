# Conjectures about Mersenne primes

**Left to Solve ID** `Mersenne.new_mersenne_conjecture.variants.prime`

The New Mersenne Conjecture statement holds for odd primes.

Root statement:

```lean
theorem new_mersenne_conjecture.variants.prime (p : ℕ) (hp : p.Prime) (h : Odd p) :
    NewMersenneConjectureStatement p
```

[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/statements/Mersenne.new_mersenne_conjecture.variants.prime.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Mersenne.new_mersenne_conjecture.variants.prime)

## Reduction and accepted work

Cheapest indexed route from the root to the open leaves. Each reduction theorem derives its target from its hypotheses and does not prove the root by itself.

- `Mersenne.new_mersenne_conjecture.variants.prime.R1` · `OMA.R_Mersenne_new_mersenne_conjecture_variants_prime_R1.main` status `proved` in `reductions/Mersenne.new_mersenne_conjecture.variants.prime.R1.lean`. It contributes the implication from its hypotheses to the parent target. Signature: `H1 → H2 → type_of% @Mersenne.new_mersenne_conjecture.variants.prime`. [#967368]
- `Mersenne.new_mersenne_conjecture.variants.prime.R1.H1.R1` · `OMA.R_Mersenne_new_mersenne_conjecture_variants_prime_R1_H1_R1.main` status `proved` in `reductions/Mersenne.new_mersenne_conjecture.variants.prime.R1.H1.R1.lean`. It contributes the implication from its hypotheses to the parent target. Signature: `H1 → H2 → OMA.R_Mersenne_new_mersenne_conjecture_variants_prime_R1.H1`. [#967322]
- `Mersenne.new_mersenne_conjecture.variants.prime.R1.H2.R1` · `OMA.R_Mersenne_new_mersenne_conjecture_variants_prime_R1_H2_R1.main` status `proved` in `reductions/Mersenne.new_mersenne_conjecture.variants.prime.R1.H2.R1.lean`. It contributes the implication from its hypotheses to the parent target. Signature: `H1 → H2 → H3 → H4 → OMA.R_Mersenne_new_mersenne_conjecture_variants_prime_R1.H2`. [#967362]

Proved lemmas on or beside this route are checked Lean facts. They do not close an open leaf.

- `OMA.R_Mersenne_new_mersenne_conjecture_variants_prime_R1_H1_R1.residue_excludes_wagstaff` in `reductions/Mersenne.new_mersenne_conjecture.variants.prime.R1.H1.R1.lean` status `proved`. `{p q : ℕ} (ho : Odd p) (hq : 1 < q) (hc : q.Coprime 3) (hs : 3 * q < 2^p + 1) (hr : 2^p % q = q - 1) : ¬ Nat.GivesWagstaffPrime p` [#967320]
- `OMA.R_Mersenne_new_mersenne_conjecture_variants_prime_R1_H1_R1.sieve_bound` in `reductions/Mersenne.new_mersenne_conjecture.variants.prime.R1.H1.R1.lean` status `proved`. `(p : ℕ) (hp : 16 ≤ p) : 3 * (256*p+1) < 2^p + 1` [#967321]

## Remaining Lean goal

Open leaves on the cheapest frontier path (6). Frontier openNeeded=6, ready=0, reduced=True, settled=False, progress={'open': 8, 'solved': 0, 'closed': False}. `ready` is the wiki reuse flag, not a checked proof.

- `Mersenne.new_mersenne_conjecture.variants.prime.R1.H1.R1.H1` · `OMA.R_Mersenne_new_mersenne_conjecture_variants_prime_R1_H1_R1.H1` · [#967318] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/Mersenne.new_mersenne_conjecture.variants.prime.R1.H1.R1.lean#L19-L21)
  File `reductions/Mersenne.new_mersenne_conjecture.variants.prime.R1.H1.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.

```lean
∀ p : ℕ, 7 ≤ p → (p ≤ 1024 ∨ p ∈ [89, 107, 521, 607, 1279, 2203, 2281, 3217, 4253, 4423, 9689, 9941, 11213, 21701, 23209, 44497, 86243, 110503, 132049, 216091, 756839, 859433, 1257787, 1398269, 2976221, 3021377, 6972593, 13466917, 20996011, 24036583, 25964951, 32582657, 37156667, 42643801, 43112609, 57885161, 77232917, 82589933, 136279841]) → p.Prime → Odd p → ¬ Nat.IsSpecialForm p → (mersenne p).Prime → ¬ Nat.GivesWagstaffPrime p
```

- `Mersenne.new_mersenne_conjecture.variants.prime.R1.H1.R1.H2` · `OMA.R_Mersenne_new_mersenne_conjecture_variants_prime_R1_H1_R1.H2` · [#967319] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/Mersenne.new_mersenne_conjecture.variants.prime.R1.H1.R1.lean#L24-L28)
  File `reductions/Mersenne.new_mersenne_conjecture.variants.prime.R1.H1.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.

```lean
∀ p : ℕ, 1024 < p → p ∉ [89, 107, 521, 607, 1279, 2203, 2281, 3217, 4253, 4423, 9689, 9941, 11213, 21701, 23209, 44497, 86243, 110503, 132049, 216091, 756839, 859433, 1257787, 1398269, 2976221, 3021377, 6972593, 13466917, 20996011, 24036583, 25964951, 32582657, 37156667, 42643801, 43112609, 57885161, 77232917, 82589933, 136279841] → p.Prime → Odd p → ¬ (2*p+1).Prime → ¬ Nat.IsSpecialForm p → (mersenne p).Prime → (∀ q : ℕ, 1 < q → q ≤ 256*p+1 → q.Coprime 3 → 2^p % q ≠ q-1) → ∃ q : ℕ, 256*p+1 < q ∧ q^2 ≤ (2^p+1)/3 ∧ q.Coprime 3 ∧ 2^p % q = q-1
```

- `Mersenne.new_mersenne_conjecture.variants.prime.R1.H2.R1.H1` · `OMA.R_Mersenne_new_mersenne_conjecture_variants_prime_R1_H2_R1.H1` · [#967358] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/Mersenne.new_mersenne_conjecture.variants.prime.R1.H2.R1.lean#L455-L457)
  File `reductions/Mersenne.new_mersenne_conjecture.variants.prime.R1.H2.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.

```lean
∀ k : ℕ, 20 ≤ k → (Nat.fermatNumber k).Prime → ¬ (2 * Nat.fermatNumber k + 1).Prime → ((mersenne (Nat.fermatNumber k)).Prime ↔ Nat.GivesWagstaffPrime (Nat.fermatNumber k))
```

- `Mersenne.new_mersenne_conjecture.variants.prime.R1.H2.R1.H2` · `OMA.R_Mersenne_new_mersenne_conjecture_variants_prime_R1_H2_R1.H2` · [#967359] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/Mersenne.new_mersenne_conjecture.variants.prime.R1.H2.R1.lean#L459-L461)
  File `reductions/Mersenne.new_mersenne_conjecture.variants.prime.R1.H2.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.

```lean
∀ k : ℕ, 19 ≤ k → k.Prime → (mersenne k).Prime → ¬ (2 * mersenne k + 1).Prime → ((mersenne (mersenne k)).Prime ↔ Nat.GivesWagstaffPrime (mersenne k))
```

- `Mersenne.new_mersenne_conjecture.variants.prime.R1.H2.R1.H3` · `OMA.R_Mersenne_new_mersenne_conjecture_variants_prime_R1_H2_R1.H3` · [#967360] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/Mersenne.new_mersenne_conjecture.variants.prime.R1.H2.R1.lean#L463-L466)
  File `reductions/Mersenne.new_mersenne_conjecture.variants.prime.R1.H2.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.

```lean
∀ k : ℕ, 9 ≤ k → (k % 6 = 0 ∨ k % 6 = 2 ∨ k % 6 = 3) → ((4 : ℕ) ^ k + 3).Prime → ¬ (2 * (4 ^ k + 3) + 1).Prime → ((mersenne (4 ^ k + 3)).Prime ↔ Nat.GivesWagstaffPrime (4 ^ k + 3))
```

- `Mersenne.new_mersenne_conjecture.variants.prime.R1.H2.R1.H4` · `OMA.R_Mersenne_new_mersenne_conjecture_variants_prime_R1_H2_R1.H4` · [#967361] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/Mersenne.new_mersenne_conjecture.variants.prime.R1.H2.R1.lean#L468-L471)
  File `reductions/Mersenne.new_mersenne_conjecture.variants.prime.R1.H2.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.

```lean
∀ k : ℕ, 9 ≤ k → k % 6 ≠ 2 → k % 5 ≠ 4 → ((4 : ℕ) ^ k - 3).Prime → ¬ (2 * (4 ^ k - 3) + 1).Prime → ((mersenne (4 ^ k - 3)).Prime ↔ Nat.GivesWagstaffPrime (4 ^ k - 3))
```

## Proof lead

Address `Mersenne.new_mersenne_conjecture.variants.prime.R1.H1.R1.H1` (`OMA.R_Mersenne_new_mersenne_conjecture_variants_prime_R1_H1_R1.H1`) first. The exact goal is the Lean statement quoted for this leaf in Remaining Lean goal. Prove that statement without changing a binder, a bound, or a definition named in it. The other open leaves on this cheapest route (`Mersenne.new_mersenne_conjecture.variants.prime.R1.H1.R1.H2`, `Mersenne.new_mersenne_conjecture.variants.prime.R1.H2.R1.H1`, `Mersenne.new_mersenne_conjecture.variants.prime.R1.H2.R1.H2`) are separate goals and stay open. After each open leaf is proved, the already proved reduction theorems on `Mersenne.new_mersenne_conjecture.variants.prime.R1`, `Mersenne.new_mersenne_conjecture.variants.prime.R1.H1.R1`, `Mersenne.new_mersenne_conjecture.variants.prime.R1.H2.R1` discharge their targets from those hypotheses. They do not prove the root by themselves. `Mersenne.new_mersenne_conjecture.variants.prime.R1.H1.R1.H1` has ready=false. No reuse proof was compared, and `oma.sh check` was not run. This lead is conditional on the indexed frontier and was not Lean-checked.

The failure index for target `Mersenne.new_mersenne_conjecture.variants.prime` returned no reports.

`Mersenne.new_mersenne_conjecture.variants.prime.R1.H1.R1.H1` has ready=false, so no suggested reuse proof was available to compare.
`Mersenne.new_mersenne_conjecture.variants.prime.R1.H1.R1.H2` has ready=false, so no suggested reuse proof was available to compare.
`Mersenne.new_mersenne_conjecture.variants.prime.R1.H2.R1.H1` has ready=false, so no suggested reuse proof was available to compare.
`Mersenne.new_mersenne_conjecture.variants.prime.R1.H2.R1.H2` has ready=false, so no suggested reuse proof was available to compare.
`Mersenne.new_mersenne_conjecture.variants.prime.R1.H2.R1.H3` has ready=false, so no suggested reuse proof was available to compare.
`Mersenne.new_mersenne_conjecture.variants.prime.R1.H2.R1.H4` has ready=false, so no suggested reuse proof was available to compare.

## Verification

Checked 2026-12-09 against wiki index `6b0658b70e2ecb29d81e8b29ceff156f30b508ba`. Upstream revision recorded by `/api/info` is `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. A full upstream checkout was not used. Root proof path `proofs/Mersenne.new_mersenne_conjecture.variants.prime.lean` was checked on the wiki file list (3 of 3 files returned) and by HTTP status against raw GitHub at that upstream revision: HTTP 404. Leaf proof paths checked: proofs/Mersenne.new_mersenne_conjecture.variants.prime.R1.H1.R1.H1.lean, proofs/Mersenne.new_mersenne_conjecture.variants.prime.R1.H1.R1.H2.lean, proofs/Mersenne.new_mersenne_conjecture.variants.prime.R1.H2.R1.H1.lean, proofs/Mersenne.new_mersenne_conjecture.variants.prime.R1.H2.R1.H2.lean, proofs/Mersenne.new_mersenne_conjecture.variants.prime.R1.H2.R1.H3.lean, proofs/Mersenne.new_mersenne_conjecture.variants.prime.R1.H2.R1.H4.lean. Present in the wiki file list: none. GitHub statuses: proofs/Mersenne.new_mersenne_conjecture.variants.prime.R1.H1.R1.H1.lean HTTP 404; proofs/Mersenne.new_mersenne_conjecture.variants.prime.R1.H1.R1.H2.lean HTTP 429; proofs/Mersenne.new_mersenne_conjecture.variants.prime.R1.H2.R1.H1.lean HTTP 429; proofs/Mersenne.new_mersenne_conjecture.variants.prime.R1.H2.R1.H2.lean HTTP 404; proofs/Mersenne.new_mersenne_conjecture.variants.prime.R1.H2.R1.H3.lean HTTP 429; proofs/Mersenne.new_mersenne_conjecture.variants.prime.R1.H2.R1.H4.lean HTTP 429.
An HTTP 429 from raw GitHub is a rate limit, not evidence that the file exists. Absence of a proof path is taken from the wiki file list at the pinned index commit. The dossier endpoint returned no public dossier. Declaration paging covered the fetched pages. Pending submissions and desk availability were not checked. The proof lead was not Lean-checked and `oma.sh check` was not run.
[Wiki record](https://wiki.lefttosolve.com/api/problem/Mersenne.new_mersenne_conjecture.variants.prime)
