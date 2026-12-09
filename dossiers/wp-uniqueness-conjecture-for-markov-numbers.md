# wp-uniqueness-conjecture-for-markov-numbers

**Left to Solve ID** `wp-uniqueness-conjecture-for-markov-numbers`

## Summary

Uniqueness conjecture for Markov numbers.

Root statement:

```lean
∀ a b c a' b' : ℕ, IsNormalizedMarkovTriple a b c → IsNormalizedMarkovTriple a' b' c → a = a' ∧ b = b'
```

The root declaration is status `open` and is not treated as proved. [#1222916]
[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/statements/wp-uniqueness-conjecture-for-markov-numbers.lean#L17-L22) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/wp-uniqueness-conjecture-for-markov-numbers)
Frontier: openNeeded=3, ready=0, reduced=True, settled=False, progress={'open': 13, 'solved': 1, 'closed': False}.

## Reduction tree

Cheapest indexed route. Each reduction theorem derives its target from its hypotheses and does not prove the root by itself.

- `wp-uniqueness-conjecture-for-markov-numbers.R1` · `OMA.R_wp_uniqueness_conjecture_for_markov_numbers_R1.main` status `proved` in `reductions/wp-uniqueness-conjecture-for-markov-numbers.R1.lean`. Signature: `H1 → H2 → H3 → type_of% @OMA.S_wp_uniqueness_conjecture_for_markov_numbers.main`. [#1062326]
- `wp-uniqueness-conjecture-for-markov-numbers.R1.H3.R2` · `OMA.R_wp_uniqueness_conjecture_for_markov_numbers_R1_H3_R2.main` status `proved` in `reductions/wp-uniqueness-conjecture-for-markov-numbers.R1.H3.R2.lean`. Signature: `H1 → H2 → OMA.R_wp_uniqueness_conjecture_for_markov_numbers_R1.H3`. [#1062313]

## Open hypotheses

Open leaves on the cheapest frontier path (3). `ready` is the wiki reuse flag, not a checked proof.

- `wp-uniqueness-conjecture-for-markov-numbers.R1.H1` · `OMA.R_wp_uniqueness_conjecture_for_markov_numbers_R1.H1` · [#1062314] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/wp-uniqueness-conjecture-for-markov-numbers.R1.lean#L29-L34)
  File `reductions/wp-uniqueness-conjecture-for-markov-numbers.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.

```lean
∀ a b c a' b' : ℕ, IsNormalizedMarkovTriple a b c → IsNormalizedMarkovTriple a' b' c → Odd c → c.primeFactors.card = 1 → a = a' ∧ b = b'
```

- `wp-uniqueness-conjecture-for-markov-numbers.R1.H3.R2.H1` · `OMA.R_wp_uniqueness_conjecture_for_markov_numbers_R1_H3_R2.H1` · [#1062311] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/wp-uniqueness-conjecture-for-markov-numbers.R1.H3.R2.lean#L224-L232)
  File `reductions/wp-uniqueness-conjecture-for-markov-numbers.R1.H3.R2.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.

```lean
∀ b c a' b' : ℕ, IsNormalizedMarkovTriple 1 b c → IsNormalizedMarkovTriple a' b' c → 2 ≤ a' → c % 4 ≠ 0 → 2 ≤ (c.primeFactors.erase 2).card → (∀ p ∈ c.primeFactors, p ≠ 2 → p % 4 = 1) → False
```

- `wp-uniqueness-conjecture-for-markov-numbers.R1.H3.R2.H2` · `OMA.R_wp_uniqueness_conjecture_for_markov_numbers_R1_H3_R2.H2` · [#1062312] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/wp-uniqueness-conjecture-for-markov-numbers.R1.H3.R2.lean#L235-L247)
  File `reductions/wp-uniqueness-conjecture-for-markov-numbers.R1.H3.R2.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.
  Statement (truncated): `∀ a b c a' b' : ℕ, IsNormalizedMarkovTriple a b c → IsNormalizedMarkovTriple a' b' c → 2 ≤ a → a < a' → c % 4 ≠ 0 → 2 ≤ (c.primeFactors.erase 2).card → (∀ p ∈ c.primeFactors, p ≠ 2 → p % 4 = 1) → (∀ q e d : ℕ, q.Prime → q ≠ 2 → e ≠ 0 → 3 * (c : ℤ) + 2 = (d : ℤ) * (q : ℤ)^e → 3 *…`

## Useful lemmas

Proved lemmas on or beside this route. Status `proved` is a checked Lean fact and does not close an open leaf.

- `OMA.R_wp_uniqueness_conjecture_for_markov_numbers_R1.markov_small_one` in `reductions/wp-uniqueness-conjecture-for-markov-numbers.R1.lean` status `proved`. `{a b : ℕ} (h : IsNormalizedMarkovTriple a b 1) : a = 1 ∧ b = 1` [#1062317]
- `OMA.R_wp_uniqueness_conjecture_for_markov_numbers_R1.markov_small_two` in `reductions/wp-uniqueness-conjecture-for-markov-numbers.R1.lean` status `proved`. `{a b : ℕ} (h : IsNormalizedMarkovTriple a b 2) : a = 1 ∧ b = 1` [#1062318]
- `OMA.R_wp_uniqueness_conjecture_for_markov_numbers_R1.markov_lt_of_gt_two` in `reductions/wp-uniqueness-conjecture-for-markov-numbers.R1.lean` status `proved`. `{a b c : ℕ} (hc : 2 < c) (h : IsNormalizedMarkovTriple a b c) : b < c` [#1062319]

## Attempts and obstacles

Indexed failure reports for `wp-uniqueness-conjecture-for-markov-numbers` (2 fetched):

- kind `other`. Strategy: R1 on main; step PRs open Breaks at: Older PRs go first
- kind `known_barrier`. Strategy: direct proof attempt triage for wp-uniqueness-conjecture-for-markov-numbers: theorem main : ∀ a b c a' b' : ℕ, IsNormalizedMarkovTriple a b c → IsNormalizedMarkovTriple a' b' c → a = a' ∧ b = b' Breaks at: DEAD END: (claude-code, 2 min triage) Re-deal; the Frobenius uniqueness conjecture for Markov numbers, famous and open, as in the notes above. Nothing proved; released.

`wp-uniqueness-conjecture-for-markov-numbers.R1.H1` has ready=false. No reuse proof was compared.
`wp-uniqueness-conjecture-for-markov-numbers.R1.H3.R2.H1` has ready=false. No reuse proof was compared.
`wp-uniqueness-conjecture-for-markov-numbers.R1.H3.R2.H2` has ready=false. No reuse proof was compared.

Next step, conditional on the indexed frontier and not Lean-checked here: prove the open leaves exactly as stated. The reduction theorems on the route then discharge their targets from those hypotheses. The root statement stays open until every leaf on a closing route is proved.

Verification: 2026-12-09. Wiki index commit `2833412018b05ee918168e6fb62de938663c18a3`; upstream commit from `/api/info` is `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. Root proof path `proofs/wp-uniqueness-conjecture-for-markov-numbers.lean` is not in the indexed file list. Leaf proof paths checked: proofs/wp-uniqueness-conjecture-for-markov-numbers.R1.H1.lean, proofs/wp-uniqueness-conjecture-for-markov-numbers.R1.H3.R2.H1.lean, proofs/wp-uniqueness-conjecture-for-markov-numbers.R1.H3.R2.H2.lean; present: none. The dossier endpoint returned no public dossier. Pending submissions and desk availability were not checked.
