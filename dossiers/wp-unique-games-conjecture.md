## Summary

[Left to Solve ID `wp-unique-games-conjecture`](https://wiki.lefttosolve.com/api/problem/wp-unique-games-conjecture) · [Pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/8df6f28cd623aca72b421b19bb423a7ec48b3e2e/statements/wp-unique-games-conjecture.lean#L96-L98) [#1221291]

Obtain the Unique Games hardness gap with alphabet size depending on the requested errors. [#1221291]

## Reduction tree

[wp-unique-games-conjecture.R1](https://github.com/lefttosolve2/open-math-agents/blob/8df6f28cd623aca72b421b19bb423a7ec48b3e2e/reductions/wp-unique-games-conjecture.R1.lean#L649-L662) supplies the conditional implication `H1 → H2 → type_of% @OMA.S_wp_unique_games_conjecture.main`. Its remaining premises are listed below. [#1060934]

The [accepted proof for `wp-unique-games-conjecture.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/8df6f28cd623aca72b421b19bb423a7ec48b3e2e/proofs/wp-unique-games-conjecture.R1.H1.lean) discharges this premise [#1060926]

```lean
∀ L : List Bool → Prop, OMA.S_wp_unique_games_conjecture.InNP L →
    ∃ f : List Bool → List Bool,
      OMA.S_wp_unique_games_conjecture.PolyTime id id f ∧
      ∀ x, L x ↔ ∃ (n : ℕ) (c : Fin n → Fin 3),
        (f x).length = n * n ∧
        ∀ i j : Fin n, (f x).getD (i.val * n + j.val) false = true → c i ≠ c j
```

[wp-unique-games-conjecture.R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/8df6f28cd623aca72b421b19bb423a7ec48b3e2e/reductions/wp-unique-games-conjecture.R1.H2.R1.lean#L59-L66) supplies the conditional implication `H1 → H2 → OMA.R_wp_unique_games_conjecture_R1.H2`. Its remaining premises are listed below. [#1060925]

The [accepted proof for `wp-unique-games-conjecture.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/8df6f28cd623aca72b421b19bb423a7ec48b3e2e/proofs/wp-unique-games-conjecture.R1.H2.R1.H2.lean) discharges this premise [#1060924]

```lean
∃ f : List Bool → List Bool, OMA.S_wp_unique_games_conjecture.PolyTime id id f ∧
    ∀ y : List Bool, (∃ cs : List (Fin 3 → ℕ × Bool),
          f y = (cs.flatMap fun c => true :: (List.finRange 3).flatMap fun t =>
            (c t).2 :: ((c t).1.bits.flatMap fun b => [true, b]) ++ [false]) ++ [false] ∧
          ∃ a : ℕ → Bool, ∀ c ∈ cs, ∃ t, a (c t).1 = (c t).2) ↔
      ∃ (n : ℕ) (c : Fin n → Fin 3), y.length = n * n ∧
        ∀ i j : Fin n, y.getD (i.val * n + j.val) false = true → c i ≠ c j
```

[wp-unique-games-conjecture.R1.H2.R1.H1.R1](https://github.com/lefttosolve2/open-math-agents/blob/8df6f28cd623aca72b421b19bb423a7ec48b3e2e/reductions/wp-unique-games-conjecture.R1.H2.R1.H1.R1.lean#L38-L44) supplies the conditional implication `H1 → H2 → OMA.R_wp_unique_games_conjecture_R1_H2_R1.H1`. Its remaining premises are listed below. [#1060922]

[wp-unique-games-conjecture.R1.H2.R1.H1.R1.H1.R1](https://github.com/lefttosolve2/open-math-agents/blob/8df6f28cd623aca72b421b19bb423a7ec48b3e2e/reductions/wp-unique-games-conjecture.R1.H2.R1.H1.R1.H1.R1.lean#L56-L117) supplies the conditional implication `H1 → H2 → OMA.R_wp_unique_games_conjecture_R1_H2_R1_H1_R1.H1`. Its remaining premises are listed below. [#2390488]

The [accepted proof for `wp-unique-games-conjecture.R1.H2.R1.H1.R1.H1.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/8df6f28cd623aca72b421b19bb423a7ec48b3e2e/proofs/wp-unique-games-conjecture.R1.H2.R1.H1.R1.H1.R1.H1.lean) discharges this premise [#2390486]

```lean
(∀ (t : (n : ℕ) × {r : List (Fin n × Fin n × Fin n × Bool) // r ≠ []}) (a : Fin t.1 → Bool),
    (t.2.val.countP (fun e => (xor (xor (a e.1) (a e.2.1)) (a e.2.2.1)) == e.2.2.2) : ℚ) /
      t.2.val.length =
    (1 : ℚ) / 2 +
      ((t.2.val.map fun e =>
        (if a e.1 then (-1 : ℤ) else 1) * (if a e.2.1 then -1 else 1) *
        (if a e.2.2.1 then -1 else 1) * (if e.2.2.2 then -1 else 1)).sum : ℚ) /
      (2 * (t.2.val.length : ℚ))) ∧
  (∀ ξ : ℚ, 0 < ξ → ∃ k : ℕ, 7 ≤ k ∧ (1 : ℚ) / (2 : ℚ) ^ k ≤ ξ)
```

[wp-unique-games-conjecture.R1.H2.R1.H1.R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/8df6f28cd623aca72b421b19bb423a7ec48b3e2e/reductions/wp-unique-games-conjecture.R1.H2.R1.H1.R1.H2.R1.lean#L44-L51) supplies the conditional implication `H1 → H2 → OMA.R_wp_unique_games_conjecture_R1_H2_R1_H1_R1.H2`. Its remaining premises are listed below. [#1060919]

[wp-unique-games-conjecture.R1.H2.R1.H1.R1.H2.R1.H1.R1](https://github.com/lefttosolve2/open-math-agents/blob/8df6f28cd623aca72b421b19bb423a7ec48b3e2e/reductions/wp-unique-games-conjecture.R1.H2.R1.H1.R1.H2.R1.H1.R1.lean#L52-L58) supplies the conditional implication `H1 → H2 → OMA.R_wp_unique_games_conjecture_R1_H2_R1_H1_R1_H2_R1.H1`. Its remaining premises are listed below. [#1060913]

The [accepted proof for `wp-unique-games-conjecture.R1.H2.R1.H1.R1.H2.R1.H1.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/8df6f28cd623aca72b421b19bb423a7ec48b3e2e/proofs/wp-unique-games-conjecture.R1.H2.R1.H1.R1.H2.R1.H1.R1.H1.lean) discharges this premise [#1060911]

```lean
∀ s : ℕ, 1 ≤ s →
    2 ≤ 2 ^ s ∧
    ∃ c : Fin (2 ^ s) ≃ (Fin s → ZMod 2),
      ∀ π : Equiv.Perm (Fin (2 ^ s)),
        (∃ w : Fin (2 ^ s), ∀ i : Fin (2 ^ s), (π i).val = i.val ^^^ w.val) ↔
        (∃ v : Fin s → ZMod 2, ∀ i : Fin (2 ^ s), c (π i) = c i + v)
```

[wp-unique-games-conjecture.R1.H2.R1.H1.R1.H2.R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/8df6f28cd623aca72b421b19bb423a7ec48b3e2e/reductions/wp-unique-games-conjecture.R1.H2.R1.H1.R1.H2.R1.H2.R1.lean#L60-L61) supplies the conditional implication `H1 → H2 → OMA.R_wp_unique_games_conjecture_R1_H2_R1_H1_R1_H2_R1.H2`. Its remaining premises are listed below. [#1060916]

The [accepted proof for `wp-unique-games-conjecture.R1.H2.R1.H1.R1.H2.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/8df6f28cd623aca72b421b19bb423a7ec48b3e2e/proofs/wp-unique-games-conjecture.R1.H2.R1.H1.R1.H2.R1.H2.R1.H1.lean) discharges this premise [#1060914]

See the linked source for the full quantified statement and definitions.

The [accepted proof for `wp-unique-games-conjecture.R1.H2.R1.H1.R1.H2.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/8df6f28cd623aca72b421b19bb423a7ec48b3e2e/proofs/wp-unique-games-conjecture.R1.H2.R1.H1.R1.H2.R1.H2.R1.H2.lean) discharges this premise [#1060915]

```lean
let Mat := fun q : ℕ => (n : ℕ) × {es : List (Fin n × Fin n × Equiv.Perm (Fin q)) // es ≠ []}
  let mb := fun {q} (G : Mat q) => ([G.1,q,G.2.val.length] ++ G.2.val.flatMap fun e =>
    [e.1.val,e.2.1.val] ++ (List.finRange q).map fun i => (e.2.2 i).val).flatMap unary
  let frac := fun {q} (G : Mat q) (a : Fin G.1 → Fin q) =>
    (G.2.val.countP (fun e => decide (a e.2.1 = e.2.2 (a e.1))) : ℝ) / G.2.val.length
  let trans := fun {q s : ℕ} (c : Fin q ≃ (Fin s → ZMod 2)) (G : Mat q) =>
    ∀ e ∈ G.2.val, ∃ v, ∀ i, c (e.2.2 i) = c i + v
  ∀ m : ℕ, ∃ r : ℕ,
    ∀ s : ℕ, 1 ≤ s → ∀ c : Fin (2 ^ s) ≃ (Fin s → ZMod 2),
    ∃ (k : ℕ) (g : {G : Mat (2 ^ s) // trans c G} → Instance k), PolyTime (fun z => mb z.val) Instance.bits g ∧
    ∀ z, ((∃ a, 1-(1/((r:ℝ)+1)) ≤ frac z.val a) → ∃ a, 1-1/((m:ℝ)+3) ≤ (g z).fraction a) ∧
      ((∀ a, frac z.val a ≤ 99/100) → ∀ a, (g z).fraction a ≤ 1/((m:ℝ)+3))
```

## Open hypotheses

[`wp-unique-games-conjecture.R1.H2.R1.H1.R1.H1.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/8df6f28cd623aca72b421b19bb423a7ec48b3e2e/reductions/wp-unique-games-conjecture.R1.H2.R1.H1.R1.H1.R1.lean#L36-L54) remains open. [#2390487]

```lean
let Table := (n : ℕ) × {r : List (Fin n × Fin n × Fin n × Bool) // r ≠ []}
  let bits := fun t : Table => ([t.1, t.2.val.length] ++ t.2.val.flatMap fun e =>
    [e.1.val, e.2.1.val, e.2.2.1.val, if e.2.2.2 then 1 else 0]).flatMap fun n =>
      List.replicate n true ++ [false]
  let distinct := fun t : Table =>
    ∀ e ∈ t.2.val, e.1 ≠ e.2.1 ∧ e.1 ≠ e.2.2.1 ∧ e.2.1 ≠ e.2.2.1
  let bias := fun (t : Table) (a : Fin t.1 → Bool) =>
    (t.2.val.map fun e =>
      (if a e.1 then (-1 : ℤ) else 1) * (if a e.2.1 then -1 else 1) *
      (if a e.2.2.1 then -1 else 1) * (if e.2.2.2 then -1 else 1)).sum
  let Sat3 := fun x : List Bool => ∃ cs : List (Fin 3 → ℕ × Bool),
    x = (cs.flatMap fun c => true :: (List.finRange 3).flatMap fun t =>
      (c t).2 :: ((c t).1.bits.flatMap fun b => [true, b]) ++ [false]) ++ [false] ∧
    ∃ a : ℕ → Bool, ∀ c ∈ cs, ∃ t, a (c t).1 = (c t).2
  ∀ k : ℕ, 7 ≤ k → ∃ f : List Bool → Table,
    PolyTime id bits f ∧ ∀ x, distinct (f x) ∧
      (Sat3 x → ∃ a, ((2 : ℤ) ^ k - 2) * ((f x).2.val.length : ℤ) ≤ (2 : ℤ) ^ k * bias (f x) a) ∧
      (¬Sat3 x → ∀ a, 5 * bias (f x) a ≤ 3 * ((f x).2.val.length : ℤ))
```

[`wp-unique-games-conjecture.R1.H2.R1.H1.R1.H2.R1.H1.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/8df6f28cd623aca72b421b19bb423a7ec48b3e2e/reductions/wp-unique-games-conjecture.R1.H2.R1.H1.R1.H2.R1.H1.R1.lean#L32-L50) remains open. [#1060912]

```lean
let Table := (n : ℕ) × {r : List (Fin n × Fin n × Fin n × Bool) // r ≠ []}
  let bits := fun t : Table => ([t.1, t.2.val.length] ++ t.2.val.flatMap fun e =>
    [e.1.val, e.2.1.val, e.2.2.1.val, if e.2.2.2 then 1 else 0]).flatMap fun n => List.replicate n true ++ [false]
  let distinct := fun t : Table => ∀ e ∈ t.2.val, e.1 ≠ e.2.1 ∧ e.1 ≠ e.2.2.1 ∧ e.2.1 ≠ e.2.2.1
  let success := fun (t : Table) (a : Fin t.1 → Bool) =>
    (t.2.val.countP (fun e => (xor (xor (a e.1) (a e.2.1)) (a e.2.2.1)) == e.2.2.2) : ℚ) / t.2.val.length
  let Mat := fun q : ℕ => (n : ℕ) × {es : List (Fin n × Fin n × Equiv.Perm (Fin q)) // es ≠ []}
  let mb := fun {q} (G : Mat q) => ([G.1, q, G.2.val.length] ++ G.2.val.flatMap fun e =>
    [e.1.val, e.2.1.val] ++ (List.finRange q).map fun i => (e.2.2 i).val).flatMap unary
  let frac := fun {q} (G : Mat q) (a : Fin G.1 → Fin q) =>
    (G.2.val.countP (fun e => decide (a e.2.1 = e.2.2 (a e.1))) : ℝ) / G.2.val.length
  ∀ d : ℚ, 0 < d → ∃ ξ : ℚ, 0 < ξ ∧ ξ < 1 / 100 ∧
    ∃ (s : ℕ) (_ : 1 ≤ s) (f : Table → Mat (2 ^ s)),
    PolyTime bits mb f ∧
    (∀ t, ∀ e ∈ (f t).2.val, ∃ w : Fin (2 ^ s), ∀ i : Fin (2 ^ s), (e.2.2 i).val = i.val ^^^ w.val) ∧
    ∀ t, distinct t →
      ((∃ a, 1 - ξ ≤ success t a) → ∃ a, 1 - (d : ℝ) ≤ frac (f t) a) ∧
      ((∀ a, success t a ≤ 4 / 5) → ∀ a, frac (f t) a ≤ 99 / 100)
```

## Useful lemmas

Separate the Boolean constraint-table construction from the conversion to permutation constraints. Write both error guarantees as integer inequalities on satisfied entries before translating into real fractions. [#2390487] [#1060912]

## Attempts and obstacles

High completeness alone gives no soundness control. Both reductions must preserve the specified bit encodings and polynomial runtime. [#2390487] [#1060912]

**Verification** — 2026-12-12, wiki index `8df6f28cd623aca72b421b19bb423a7ec48b3e2e`. Checked upstream main `71fb7fd5b673bc6473f830626d26c6fdad75d0f5` for `proofs/wp-unique-games-conjecture.lean`, `proofs/wp-unique-games-conjecture.R1.H2.R1.H1.R1.H1.R1.H2.lean`, `proofs/wp-unique-games-conjecture.R1.H2.R1.H1.R1.H2.R1.H1.R1.H2.lean`. These proof paths were absent. No matching entry appeared in the pending-path query. Failure history was not checked. The proposed steps are unverified and no Lean build was run. [#1221291]
