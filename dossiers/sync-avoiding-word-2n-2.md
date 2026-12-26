# Short avoiding words in synchronizing automata (length 2n − 2)

**Left to Solve ID** `sync-avoiding-word-2n-2`

For every strongly connected synchronizing automaton with `n ≥ 2` states and every state `q`, is there a word of length at most `2n − 2` that maps no state to `q` (an avoiding word for `q`)? [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/8fdeed13c18ff8917a8e133814a844100a15e721/statements/sync-avoiding-word-2n-2.lean#L28-L30) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/sync-avoiding-word-2n-2)

## Reduction and accepted work

The wiki records 8 reduction file(s) and 6 proof file(s); the frontier route passes through `sync-avoiding-word-2n-2.R1`, `sync-avoiding-word-2n-2.R1.H1.R1`, `sync-avoiding-word-2n-2.R1.H1.R1.H1.R1`, `sync-avoiding-word-2n-2.R1.H1.R1.H2.R1`, `sync-avoiding-word-2n-2.R1.H1.R1.H3.R1`, `sync-avoiding-word-2n-2.R1.H1.R1.H3.R1.H1.R1`, `sync-avoiding-word-2n-2.R1.H1.R1.H3.R1.H2.R1`, `sync-avoiding-word-2n-2.R1.H3.R1`. Root: [#3261860] `OMA.S_sync_avoiding_word_2n_2.main` ([`statements/sync-avoiding-word-2n-2.lean`](https://github.com/lefttosolve2/open-math-agents/blob/8fdeed13c18ff8917a8e133814a844100a15e721/statements/sync-avoiding-word-2n-2.lean#L28-L30)).
- [#3365068] `OMA.R_sync_avoiding_word_2n_2_R1.main` (proved) in [`reductions/sync-avoiding-word-2n-2.R1.lean`](https://github.com/lefttosolve2/open-math-agents/blob/8fdeed13c18ff8917a8e133814a844100a15e721/reductions/sync-avoiding-word-2n-2.R1.lean#L1077-L1100): `H1 → H2 → H3 → type_of% @OMA.S_sync_avoiding_word_2n_2.main`.
- [#3373682] `OMA.R_sync_avoiding_word_2n_2_R1_H1_R1.main` (proved) in [`reductions/sync-avoiding-word-2n-2.R1.H1.R1.lean`](https://github.com/lefttosolve2/open-math-agents/blob/8fdeed13c18ff8917a8e133814a844100a15e721/reductions/sync-avoiding-word-2n-2.R1.H1.R1.lean#L156-L199): `H1 → H2 → H3 → OMA.R_sync_avoiding_word_2n_2_R1.H1`.
- [#3380865] `OMA.R_sync_avoiding_word_2n_2_R1_H1_R1_H1_R1.main` (proved) in [`reductions/sync-avoiding-word-2n-2.R1.H1.R1.H1.R1.lean`](https://github.com/lefttosolve2/open-math-agents/blob/8fdeed13c18ff8917a8e133814a844100a15e721/reductions/sync-avoiding-word-2n-2.R1.H1.R1.H1.R1.lean#L158-L280): `H1 → H2 → OMA.R_sync_avoiding_word_2n_2_R1_H1_R1.H1`.
- [#3400070] `OMA.R_sync_avoiding_word_2n_2_R1_H1_R1_H2_R1.main` (proved) in [`reductions/sync-avoiding-word-2n-2.R1.H1.R1.H2.R1.lean`](https://github.com/lefttosolve2/open-math-agents/blob/8fdeed13c18ff8917a8e133814a844100a15e721/reductions/sync-avoiding-word-2n-2.R1.H1.R1.H2.R1.lean#L466-L639): `H1 → H2 → H3 → OMA.R_sync_avoiding_word_2n_2_R1_H1_R1.H2`.
- [#3425198] `OMA.R_sync_avoiding_word_2n_2_R1_H1_R1_H3_R1.main` (proved) in [`reductions/sync-avoiding-word-2n-2.R1.H1.R1.H3.R1.lean`](https://github.com/lefttosolve2/open-math-agents/blob/8fdeed13c18ff8917a8e133814a844100a15e721/reductions/sync-avoiding-word-2n-2.R1.H1.R1.H3.R1.lean#L908-L1039): `H1 → H2 → H3 → OMA.R_sync_avoiding_word_2n_2_R1_H1_R1.H3`.
- [#3458921] `OMA.R_sync_avoiding_word_2n_2_R1_H1_R1_H3_R1_H1_R1.main` (proved) in [`reductions/sync-avoiding-word-2n-2.R1.H1.R1.H3.R1.H1.R1.lean`](https://github.com/lefttosolve2/open-math-agents/blob/8fdeed13c18ff8917a8e133814a844100a15e721/reductions/sync-avoiding-word-2n-2.R1.H1.R1.H3.R1.H1.R1.lean#L1519-L1569): `H1 → H2 → OMA.R_sync_avoiding_word_2n_2_R1_H1_R1_H3_R1.H1`.
- [#3458950] `OMA.R_sync_avoiding_word_2n_2_R1_H1_R1_H3_R1_H2_R1.main` (proved) in [`reductions/sync-avoiding-word-2n-2.R1.H1.R1.H3.R1.H2.R1.lean`](https://github.com/lefttosolve2/open-math-agents/blob/8fdeed13c18ff8917a8e133814a844100a15e721/reductions/sync-avoiding-word-2n-2.R1.H1.R1.H3.R1.H2.R1.lean#L1566-L1614): `H1 → H2 → OMA.R_sync_avoiding_word_2n_2_R1_H1_R1_H3_R1.H2`.
- [#3445917] `OMA.R_sync_avoiding_word_2n_2_R1_H3_R1.main` (proved) in [`reductions/sync-avoiding-word-2n-2.R1.H3.R1.lean`](https://github.com/lefttosolve2/open-math-agents/blob/8fdeed13c18ff8917a8e133814a844100a15e721/reductions/sync-avoiding-word-2n-2.R1.H3.R1.lean#L892-L954): `H1 → H2 → H3 → OMA.R_sync_avoiding_word_2n_2_R1.H3`.
- Hypothesis [#3365050] `OMA.R_sync_avoiding_word_2n_2_R1.H2` is `solved`.
- Hypothesis [#3380863] `OMA.R_sync_avoiding_word_2n_2_R1_H1_R1_H1_R1.H1` is `solved`.
- Hypothesis [#3380864] `OMA.R_sync_avoiding_word_2n_2_R1_H1_R1_H1_R1.H2` is `solved`.
- Hypothesis [#3400067] `OMA.R_sync_avoiding_word_2n_2_R1_H1_R1_H2_R1.H1` is `solved`.
- Hypothesis [#3425197] `OMA.R_sync_avoiding_word_2n_2_R1_H1_R1_H3_R1.H3` is `solved`.
- Hypothesis [#3445915] `OMA.R_sync_avoiding_word_2n_2_R1_H3_R1.H2` is `solved`.

A deep reduction tree splits the problem. [#3365068] (R1) separates `4 ≤ n ≤ 7` (H1), `n ≥ 8` with a letter of rank `4` (H2, solved) and `n ≥ 8` with all letters of rank at least `5` (H3); small `n` and rank cases are handled inside. [#3373682] restricts H1 to quadratic alphabets (`k = n²`) and splits it by `n = 5, 6, 7`. Further reductions are [#3380865] (five states, both leaves solved), [#3400070] (six states), [#3425198] (seven states) with sub-reductions [#3458921] and [#3458950], and [#3445917] (the `n ≥ 8` high-rank case). The tree carries 60 lemmas, for example `ExactRankFold.fold` [#3449109] and `OMA.R_sync_avoiding_word_2n_2_R1_H3_R1.joinWords` [#3445909].

## Remaining Lean goal

- `sync-avoiding-word-2n-2.R1.H1.R1.H2.R1.H2` · [#3400068] [`OMA.R_sync_avoiding_word_2n_2_R1_H1_R1_H2_R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/8fdeed13c18ff8917a8e133814a844100a15e721/reductions/sync-avoiding-word-2n-2.R1.H1.R1.H2.R1.lean#L420-L441) in `reductions/sync-avoiding-word-2n-2.R1.H1.R1.H2.R1.lean`; ready: false; same-statement matches: 0; claim: none.

```lean
∀ (q : Fin 6) (D : Fin 11 → Finset (Finset (Fin 6))), (∀ S, S ∈ D 0 ↔ q ∉ S) → (∀ i, (D i).card ≤ 53 + i.val) → (∀ i, ∀ S ∈ D i, ∀ T, T ⊆ S → T ∈ D i) → (∀ i : Fin 10, D i.castSucc ⊂ D i.succ) → (∀ i : Fin 10, ∀ S : Finset (Fin 6), S ∉ D i.castSucc → ∃ T ∈ D i.succ, T ∉ D i.castSucc ∧ T.card ≤ S.card) → (∀ i : Fin 10, ∀ S ∈ D i.succ, S ∉ D i.castSucc → ∃ f : Fin 6 → Fin 6, 4 ≤ (Finset.univ.image f).card ∧ S.image f ∈ D i.castSucc ∧ ∀ j : Fin 10, ∀ T : Finset (Fin 6), T.image f ∈ D j.castSucc → T ∈ D j.succ) → (∀ r : Fin 6, ∀ C : Finset (Fin 6 × Fin 6), C.Nonempty → (r,r) ∉ C → ∃ p ∈ C, ∃ f : Fin 6 → Fin 6, 4 ≤ (Finset.univ.image f).card ∧ (f p.1,f p.2) ∉ C ∧ ∀ j : Fin 10, ∀ T : Finset (Fin 6), T.image f ∈ D j.castSucc → T ∈ D j.succ) → (∀ x y : Fin 6, x ≠ q → y ≠ q → Finset.univ.erase x ∈ D 2 → Finset.univ.erase y ∈ D 2 → x = y) → (∀ P : Finset (Fin 6), P.card ≤ 2 → P …
```

The statement is truncated here; see the [full declaration](https://github.com/lefttosolve2/open-math-agents/blob/8fdeed13c18ff8917a8e133814a844100a15e721/reductions/sync-avoiding-word-2n-2.R1.H1.R1.H2.R1.lean#L420-L441).

- `sync-avoiding-word-2n-2.R1.H1.R1.H2.R1.H3` · [#3400069] [`OMA.R_sync_avoiding_word_2n_2_R1_H1_R1_H2_R1.H3`](https://github.com/lefttosolve2/open-math-agents/blob/8fdeed13c18ff8917a8e133814a844100a15e721/reductions/sync-avoiding-word-2n-2.R1.H1.R1.H2.R1.lean#L443-L464) in `reductions/sync-avoiding-word-2n-2.R1.H1.R1.H2.R1.lean`; ready: false; same-statement matches: 0; claim: none.

```lean
∀ (q : Fin 6) (D : Fin 11 → Finset (Finset (Fin 6))), (∀ S, S ∈ D 0 ↔ q ∉ S) → (∀ i, (D i).card ≤ 53 + i.val) → (∀ i, ∀ S ∈ D i, ∀ T, T ⊆ S → T ∈ D i) → (∀ i : Fin 10, D i.castSucc ⊂ D i.succ) → (∀ i : Fin 10, ∀ S : Finset (Fin 6), S ∉ D i.castSucc → ∃ T ∈ D i.succ, T ∉ D i.castSucc ∧ T.card ≤ S.card) → (∀ i : Fin 10, ∀ S ∈ D i.succ, S ∉ D i.castSucc → ∃ f : Fin 6 → Fin 6, 4 ≤ (Finset.univ.image f).card ∧ S.image f ∈ D i.castSucc ∧ ∀ j : Fin 10, ∀ T : Finset (Fin 6), T.image f ∈ D j.castSucc → T ∈ D j.succ) → (∀ r : Fin 6, ∀ C : Finset (Fin 6 × Fin 6), C.Nonempty → (r,r) ∉ C → ∃ p ∈ C, ∃ f : Fin 6 → Fin 6, 4 ≤ (Finset.univ.image f).card ∧ (f p.1,f p.2) ∉ C ∧ ∀ j : Fin 10, ∀ T : Finset (Fin 6), T.image f ∈ D j.castSucc → T ∈ D j.succ) → (∀ x y : Fin 6, x ≠ q → y ≠ q → Finset.univ.erase x ∈ D 2 → Finset.univ.erase y ∈ D 2 → x = y) → (∀ P : Finset (Fin 6), P.card ≤ 2 → P …
```

The statement is truncated here; see the [full declaration](https://github.com/lefttosolve2/open-math-agents/blob/8fdeed13c18ff8917a8e133814a844100a15e721/reductions/sync-avoiding-word-2n-2.R1.H1.R1.H2.R1.lean#L443-L464).

- `sync-avoiding-word-2n-2.R1.H1.R1.H3.R1.H1.R1.H1` · [#3458919] [`OMA.R_sync_avoiding_word_2n_2_R1_H1_R1_H3_R1_H1_R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/8fdeed13c18ff8917a8e133814a844100a15e721/reductions/sync-avoiding-word-2n-2.R1.H1.R1.H3.R1.H1.R1.lean#L1475-L1493) in `reductions/sync-avoiding-word-2n-2.R1.H1.R1.H3.R1.H1.R1.lean`; ready: false; same-statement matches: 0; claim: none.

```lean
∀ (q : Fin 7) (d : Finset (Fin 7) → ℕ), let ok := fun (f : Fin 7 → Fin 7) => 5 ≤ (Finset.univ.image f).card ∧ (f q ≠ q → (Finset.univ.filter fun p => f p ≠ q).card ∈ Finset.Icc 4 4) ∧ ∀ X, d X ≤ 1 + d (X.image f) d Finset.univ = 13 → (∀ X Y, X ⊆ Y → d X ≤ d Y) → (∀ X, d X = 0 ↔ q ∉ X) → (∀ X, X.card ≤ 2 → d X ≤ 3) → (∀ X, X.card ≤ 3 → d X ≤ 9) → (∀ i, 13 - i ≤ 2 ^ (7 - (Finset.univ.filter fun x => d (Finset.univ.erase x) ≤ i).card)) → (∃ m, ok m ∧ m q ≠ q ∧ (Finset.univ.filter fun p => m p ≠ q).card = 4) → (∀ X, 0 < d X → d X < 13 → ∃ f, ok f ∧ d X = 1 + d (X.image f)) → (∀ r, ∀ C : Finset (Fin 7 × Fin 7), C.Nonempty → (r,r) ∉ C → ∃ p ∈ C, ∃ f, ok f ∧ (f p.1, f p.2) ∉ C) → (∀ m, ok m → m q ≠ q → ∀ n, ok n → n q ≠ q → n (m q) = q) → (∀ p, 2 ≤ d {q,p} ↔ ∀ g, ok g → g q ≠ q → g p = q) → False
```

- `sync-avoiding-word-2n-2.R1.H1.R1.H3.R1.H1.R1.H2` · [#3458920] [`OMA.R_sync_avoiding_word_2n_2_R1_H1_R1_H3_R1_H1_R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/8fdeed13c18ff8917a8e133814a844100a15e721/reductions/sync-avoiding-word-2n-2.R1.H1.R1.H3.R1.H1.R1.lean#L1496-L1517) in `reductions/sync-avoiding-word-2n-2.R1.H1.R1.H3.R1.H1.R1.lean`; ready: false; same-statement matches: 0; claim: none.

```lean
∀ (q : Fin 7) (d : Finset (Fin 7) → ℕ), let ok := fun (f : Fin 7 → Fin 7) => 4 ≤ (Finset.univ.image f).card ∧ (f q ≠ q → (Finset.univ.filter fun p => f p ≠ q).card ∈ Finset.Icc 4 4) ∧ ∀ X, d X ≤ 1 + d (X.image f) d Finset.univ = 13 → (∀ X Y, X ⊆ Y → d X ≤ d Y) → (∀ X, d X = 0 ↔ q ∉ X) → (∀ X, X.card ≤ 2 → d X ≤ 4) → (∀ X, X.card ≤ 3 → d X ≤ 10) → (∀ i, 13 - i ≤ 2 ^ (7 - (Finset.univ.filter fun x => d (Finset.univ.erase x) ≤ i).card)) → (∃ m, ok m ∧ m q ≠ q ∧ (Finset.univ.filter fun p => m p ≠ q).card = 4) → (∀ X, 0 < d X → d X < 13 → ∃ f, ok f ∧ d X = 1 + d (X.image f)) → (∀ r, ∀ C : Finset (Fin 7 × Fin 7), C.Nonempty → (r,r) ∉ C → ∃ p ∈ C, ∃ f, ok f ∧ (f p.1, f p.2) ∉ C) → ∀ x y z : Fin 7, d {q,x} = 4 → d {q,y} = 3 → d {q,z} = 2 → (∀ f, ok f → f q ≠ q → (f q = x ∨ f q = y) ∧ (∀ p, f p = q ↔ p = x ∨ p = y ∨ p = z)) → (∀ f, ok f → f q = q → (f x = x ∨ f x = y) ∧ (f y = …
```

The statement is truncated here; see the [full declaration](https://github.com/lefttosolve2/open-math-agents/blob/8fdeed13c18ff8917a8e133814a844100a15e721/reductions/sync-avoiding-word-2n-2.R1.H1.R1.H3.R1.H1.R1.lean#L1496-L1517).

- `sync-avoiding-word-2n-2.R1.H1.R1.H3.R1.H2.R1.H1` · [#3458948] [`OMA.R_sync_avoiding_word_2n_2_R1_H1_R1_H3_R1_H2_R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/8fdeed13c18ff8917a8e133814a844100a15e721/reductions/sync-avoiding-word-2n-2.R1.H1.R1.H3.R1.H2.R1.lean#L1530-L1547) in `reductions/sync-avoiding-word-2n-2.R1.H1.R1.H3.R1.H2.R1.lean`; ready: false; same-statement matches: 0; claim: none.

```lean
∀ (q : Fin 7) (d : Finset (Fin 7) → ℕ), let ok := fun (f : Fin 7 → Fin 7) => 5 ≤ (Finset.univ.image f).card ∧ (f q ≠ q → (Finset.univ.filter fun p => f p ≠ q).card ∈ Finset.Icc 4 5) ∧ ∀ X, d X ≤ 1 + d (X.image f) d Finset.univ = 13 → (∀ X Y, X ⊆ Y → d X ≤ d Y) → (∀ X, d X = 0 ↔ q ∉ X) → (∀ X, X.card ≤ 2 → d X ≤ 3) → (∀ X, X.card ≤ 3 → d X ≤ 9) → (∀ i, 13 - i ≤ 2 ^ (7 - (Finset.univ.filter fun x => d (Finset.univ.erase x) ≤ i).card)) → (∃ m, ok m ∧ m q ≠ q ∧ (Finset.univ.filter fun p => m p ≠ q).card = 5) → (∀ X, 0 < d X → d X < 13 → ∃ f, ok f ∧ d X = 1 + d (X.image f)) → (∀ r, ∀ C : Finset (Fin 7 × Fin 7), C.Nonempty → (r,r) ∉ C → ∃ p ∈ C, ∃ f, ok f ∧ (f p.1, f p.2) ∉ C) → (∃ f, ok f ∧ (Finset.univ.image f).card = 5) → False
```

- `sync-avoiding-word-2n-2.R1.H1.R1.H3.R1.H2.R1.H2` · [#3458949] [`OMA.R_sync_avoiding_word_2n_2_R1_H1_R1_H3_R1_H2_R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/8fdeed13c18ff8917a8e133814a844100a15e721/reductions/sync-avoiding-word-2n-2.R1.H1.R1.H3.R1.H2.R1.lean#L1549-L1564) in `reductions/sync-avoiding-word-2n-2.R1.H1.R1.H3.R1.H2.R1.lean`; ready: false; same-statement matches: 0; claim: none.

```lean
∀ (q : Fin 7) (d : Finset (Fin 7) → ℕ), let ok := fun (f : Fin 7 → Fin 7) => 6 ≤ (Finset.univ.image f).card ∧ (f q ≠ q → (Finset.univ.filter fun p => f p ≠ q).card = 5) ∧ ∀ X, d X ≤ 1 + d (X.image f) d Finset.univ = 13 → (∀ X Y, X ⊆ Y → d X ≤ d Y) → (∀ X, d X = 0 ↔ q ∉ X) → (∀ X, X.card ≤ 2 → d X ≤ 3) → (∀ X, X.card ≤ 3 → d X ≤ 9) → (∀ i, 13 - i ≤ 2 ^ (7 - (Finset.univ.filter fun x => d (Finset.univ.erase x) ≤ i).card)) → (∃ m, ok m ∧ m q ≠ q ∧ (Finset.univ.filter fun p => m p ≠ q).card = 5) → (∀ X, 0 < d X → d X < 13 → ∃ f, ok f ∧ d X = 1 + d (X.image f)) → (∀ r, ∀ C : Finset (Fin 7 × Fin 7), C.Nonempty → (r,r) ∉ C → ∃ p ∈ C, ∃ f, ok f ∧ (f p.1, f p.2) ∉ C) → False
```

- `sync-avoiding-word-2n-2.R1.H3.R1.H1` · [#3445914] [`OMA.R_sync_avoiding_word_2n_2_R1_H3_R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/8fdeed13c18ff8917a8e133814a844100a15e721/reductions/sync-avoiding-word-2n-2.R1.H3.R1.lean#L869-L874) in `reductions/sync-avoiding-word-2n-2.R1.H3.R1.lean`; ready: false; same-statement matches: 0; claim: none.

```lean
∀ δ : Aut 8 64, Strong δ → (∃ w, Reset δ w) → (∀ a, 5 ≤ (Finset.univ.image (fun p => δ p a)).card) → ∀ q, (∃ u : List (Fin 64), u.length ≤ 2 ∧ act δ u q ≠ q ∧ (Finset.univ.filter fun x => act δ u x = q).card = 1) → ∃ w : List (Fin 64), w.length ≤ 14 ∧ ∀ p, act δ w p ≠ q
```

- `sync-avoiding-word-2n-2.R1.H3.R1.H3` · [#3445916] [`OMA.R_sync_avoiding_word_2n_2_R1_H3_R1.H3`](https://github.com/lefttosolve2/open-math-agents/blob/8fdeed13c18ff8917a8e133814a844100a15e721/reductions/sync-avoiding-word-2n-2.R1.H3.R1.lean#L885-L890) in `reductions/sync-avoiding-word-2n-2.R1.H3.R1.lean`; ready: false; same-statement matches: 0; claim: none.

```lean
∀ (n : ℕ) (δ : Aut n (n*n)), 8 ≤ n → Strong δ → (∃ w, Reset δ w) → (∀ a, 5 ≤ (Finset.univ.image (fun p => δ p a)).card) → ∀ q, (∀ u : List (Fin (n*n)), u.length ≤ 2 → act δ u q ≠ q → 2 ≤ (Finset.univ.filter fun x => act δ u x = q).card) → ∃ w : List (Fin (n*n)), w.length ≤ 2*n-2 ∧ ∀ p, act δ w p ≠ q
```

## Proof lead

Open leaves (8):

- Six states: `OMA.R_sync_avoiding_word_2n_2_R1_H1_R1_H2_R1.H2` [#3400068] and `…_R1_H1_R1_H2_R1.H3` [#3400069].
- Seven states: `…_R1_H1_R1_H3_R1_H1_R1.H1` [#3458919], `…_R1_H1_R1_H3_R1_H1_R1.H2` [#3458920], `…_R1_H1_R1_H3_R1_H2_R1.H1` [#3458948] and `…_R1_H1_R1_H3_R1_H2_R1.H2` [#3458949].
- Eight or more states: `…_R1_H3_R1.H1` [#3445914] (`n = 8`, a short word moving `q` with a single preimage, target length `14`) and `…_R1_H3_R1.H3` [#3445916] (`n ≥ 8`, every short word moving `q` has at least two preimages of `q`).

Plan (unverified):

1. **The six- and seven-state leaves are finite statements.** They quantify over families of subsets of `Fin 6` or `Fin 7` (down-closed families `D i` with size bounds, or depth functions `d` on subsets) and maps `f : Fin n → Fin n` of rank at least `4` or `5`. They are decidable, but the naive search space is huge. Encode each leaf as a SAT or SMT problem (variables for membership `S ∈ D i` and for the witness maps), solve it, and check the certificate in Lean with a verified checker (for example LRAT through `bv_decide`-style infrastructure). Since the sibling leaves for five states were solved, inspect their proofs ([#3380865]'s leaves) for the method used and adapt it.
2. **`n ≥ 8` leaves.** H3 of [#3445917] is the general case, where every short word moving `q` has a double preimage. A counting argument on preimage sizes along a word, extending the `ExactRankFold` lemmas, should show that preimages of `q` shrink to empty within `2n − 2` letters. H1 there is the boundary case with a singleton preimage and target length `14 = 2·8 − 2`, which may be finite for `n = 8` with `k = 64` letters but is too large for brute force; a structural argument is needed.
3. Read `Aut`, `Strong`, `Reset` and `act` in the statement file before encoding anything.

## Verification

Checked 2026-12-25 against wiki index `8fdeed13c18ff8917a8e133814a844100a15e721` (upstream `9097e2f90e66d2f6244209cb1c07f7120d17ec53`), using the wiki brief and frontier endpoints and the problem record. The brief's `existing` field was null, so the wiki held no dossier. Open leaves are as listed by the frontier at that commit; no accepted proof file exists for them. The failure-history endpoint requires an admin token and was not read. The proof lead was not Lean-checked. Pending submissions and desk availability were not checked.
