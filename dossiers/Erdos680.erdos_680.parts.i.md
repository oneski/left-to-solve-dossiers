# Erdős Problem 680 — i

**Left to Solve ID** `Erdos680.erdos_680.parts.i`

## Summary

Is it true that, for all sufficiently large $n$, there exists some $k$ such that $$ p(n+k)>k^2+1, $$ where $p(m)$ denotes the least prime factor of $m$?

Root statement:

```lean
theorem erdos_680.parts.i :
    ∀ᶠ (n : ℕ) in .atTop, ∃ k ≠ 0, (n + k).minFac > k^2 + 1
```

The root declaration is status `unknown` and is not treated as proved.
[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/statements/Erdos680.erdos_680.parts.i.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos680.erdos_680.parts.i)
Frontier: openNeeded=4, ready=0, reduced=True, settled=False, progress={'open': 6, 'solved': 0, 'closed': False}.

## Reduction tree

Cheapest indexed route. Each reduction theorem derives its target from its hypotheses and does not prove the root by itself.

- `Erdos680.erdos_680.parts.i.R1` · `OMA.R_Erdos680_erdos_680_parts_i_R1.main` status `proved` in `reductions/Erdos680.erdos_680.parts.i.R1.lean`. Signature: `H1 → H2 → type_of% @Erdos680.erdos_680.parts.i`. [#948466]
- `Erdos680.erdos_680.parts.i.R1.H1.R1` · `OMA.R_Erdos680_erdos_680_parts_i_R1_H1_R1.main` status `proved` in `reductions/Erdos680.erdos_680.parts.i.R1.H1.R1.lean`. Signature: `H1 → H2 → OMA.R_Erdos680_erdos_680_parts_i_R1.H1`. [#948454]
- `Erdos680.erdos_680.parts.i.R1.H2.R1` · `OMA.R_Erdos680_erdos_680_parts_i_R1_H2_R1.main` status `proved` in `reductions/Erdos680.erdos_680.parts.i.R1.H2.R1.lean`. Signature: `H1 → H2 → OMA.R_Erdos680_erdos_680_parts_i_R1.H2`. [#948459]

## Open hypotheses

Open leaves on the cheapest frontier path (4). `ready` is the wiki reuse flag, not a checked proof.

- `Erdos680.erdos_680.parts.i.R1.H1.R1.H1` · `OMA.R_Erdos680_erdos_680_parts_i_R1_H1_R1.H1` · [#948451] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/Erdos680.erdos_680.parts.i.R1.H1.R1.lean#L11-L16)
  File `reductions/Erdos680.erdos_680.parts.i.R1.H1.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.

```lean
∀ᶠ n : ℕ in atTop, n % 6 = 1 → 5 ∣ n + 4 → ∀ q : ℕ, n < q → q.Prime → (∀ r : ℕ, n < r → r < q → ¬ r.Prime) → q ≤ (q - n) ^ 2 + 1 → ∃ k : ℕ, 6 ≤ k ∧ k % 2 = 0 ∧ k % 6 ≠ 2 ∧ k ^ 4 < n ∧ n + k < q ∧ (n + k).Coprime (Nat.factorial (k ^ 2 + 1))
```

- `Erdos680.erdos_680.parts.i.R1.H1.R1.H2` · `OMA.R_Erdos680_erdos_680_parts_i_R1_H1_R1.H2` · [#948452] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/Erdos680.erdos_680.parts.i.R1.H1.R1.lean#L20-L26)
  File `reductions/Erdos680.erdos_680.parts.i.R1.H1.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.

```lean
∀ᶠ n : ℕ in atTop, n % 6 = 1 → ¬ 5 ∣ n + 4 → (7 ∣ n + 4 ∨ 11 ∣ n + 4 ∨ 13 ∣ n + 4 ∨ 17 ∣ n + 4) → ∀ q : ℕ, n < q → q.Prime → (∀ r : ℕ, n < r → r < q → ¬ r.Prime) → q ≤ (q - n) ^ 2 + 1 → ∃ k : ℕ, 6 ≤ k ∧ k % 2 = 0 ∧ k % 6 ≠ 2 ∧ k ^ 4 < n ∧ n + k < q ∧ (n + k).Coprime (Nat.factorial (k ^ 2 + 1))
```

- `Erdos680.erdos_680.parts.i.R1.H2.R1.H1` · `OMA.R_Erdos680_erdos_680_parts_i_R1_H2_R1.H1` · [#948457] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/Erdos680.erdos_680.parts.i.R1.H2.R1.lean#L29-L31)
  File `reductions/Erdos680.erdos_680.parts.i.R1.H2.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.

```lean
∀ᶠ n : ℕ in atTop, n % 30 = 3 → ¬ (n + 4).Prime → ¬ (n + 8).Prime → ∃ k ≠ 0, (n + k).minFac > k ^ 2 + 1
```

- `Erdos680.erdos_680.parts.i.R1.H2.R1.H2` · `OMA.R_Erdos680_erdos_680_parts_i_R1_H2_R1.H2` · [#948458] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/Erdos680.erdos_680.parts.i.R1.H2.R1.lean#L35-L37)
  File `reductions/Erdos680.erdos_680.parts.i.R1.H2.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.

```lean
∀ᶠ n : ℕ in atTop, (n % 30 = 13 ∨ n % 30 = 23) → ¬ (n + 4).Prime → ¬ (n + 6).Prime → ¬ (n + 8).Prime → ∃ k ≠ 0, (n + k).minFac > k ^ 2 + 1
```

## Useful lemmas

Proved lemmas on or beside this route. Status `proved` is a checked Lean fact and does not close an open leaf.

- `OMA.R_Erdos680_erdos_680_parts_i_R1.witness_bound` in `reductions/Erdos680.erdos_680.parts.i.R1.lean` status `proved`. `{n k : ℕ} (hk : 0 < k) (h : (n + k).minFac > k ^ 2 + 1) : k ^ 2 + 1 < n + k ∧ (¬ (n + k).Prime → (k ^ 2 + 1) ^ 2 < n + k)` [#948462]
- `OMA.R_Erdos680_erdos_680_parts_i_R1.minFac_gt_five` in `reductions/Erdos680.erdos_680.parts.i.R1.lean` status `proved`. `{m : ℕ} (hm : m ≠ 1) (h2 : m % 2 = 1) (h3 : m % 3 ≠ 0) (h5 : m % 5 ≠ 0) : 5 < m.minFac` [#948463]
- `OMA.R_Erdos680_erdos_680_parts_i_R1.even_case` in `reductions/Erdos680.erdos_680.parts.i.R1.lean` status `proved`. `{n : ℕ} (hn : 2 ≤ n) (he : n % 2 = 0) : (n + 1).minFac > 1 ^ 2 + 1` [#948464]

## Attempts and obstacles

Indexed failure reports for `Erdos680.erdos_680.parts.i` (1 fetched):

- kind `known_barrier`. Strategy: For odd n find k with minFac(n+k)>k^2+1 Breaks at: Prime route = prime gaps o(sqrt x), stronger than Andrica, beyond RH; composite route needs numbers free of prime factors <=k^2 in interval length k<n^{1/4}, sieve sifting limit exceeds interval

`Erdos680.erdos_680.parts.i.R1.H1.R1.H1` has ready=false. No reuse proof was compared.
`Erdos680.erdos_680.parts.i.R1.H1.R1.H2` has ready=false. No reuse proof was compared.
`Erdos680.erdos_680.parts.i.R1.H2.R1.H1` has ready=false. No reuse proof was compared.
`Erdos680.erdos_680.parts.i.R1.H2.R1.H2` has ready=false. No reuse proof was compared.

Next step, conditional on the indexed frontier and not Lean-checked here: prove `Erdos680.erdos_680.parts.i.R1.H1.R1.H1`, `Erdos680.erdos_680.parts.i.R1.H1.R1.H2`, `Erdos680.erdos_680.parts.i.R1.H2.R1.H1`, `Erdos680.erdos_680.parts.i.R1.H2.R1.H2` exactly as stated, including the quantifiers and bounds in the displayed signatures. The reduction theorems on the route then discharge their targets from those hypotheses. The root statement stays open until every leaf on a closing route is proved.

Verification: 2026-12-09. Wiki index commit `2833412018b05ee918168e6fb62de938663c18a3`; upstream commit from `/api/info` is `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. Cached upstream proof-tree sha `0aeb40eb020c95aa9f98486094e2c11fe18b1011` was used only as a prefilter; the live problem file list is the root-proof check. Root proof path `proofs/Erdos680.erdos_680.parts.i.lean` is not in the indexed file list. Leaf proof paths checked: proofs/Erdos680.erdos_680.parts.i.R1.H1.R1.H1.lean, proofs/Erdos680.erdos_680.parts.i.R1.H1.R1.H2.lean, proofs/Erdos680.erdos_680.parts.i.R1.H2.R1.H1.lean, proofs/Erdos680.erdos_680.parts.i.R1.H2.R1.H2.lean; present: none. The dossier endpoint returned no public dossier. Pending submissions and desk availability were not checked. No local Lean run and no `oma.sh check` were performed.
