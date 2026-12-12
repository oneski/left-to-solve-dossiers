## Summary

[Left to Solve ID `Erdos1160.erdos_1160.variants.sum`](https://wiki.lefttosolve.com/api/problem/Erdos1160.erdos_1160.variants.sum) · [Pinned Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/1160.lean#L81-L82) [#913151]

Compare the cumulative number of group isomorphism classes below a power of two with the count at that power. [#913151]

## Reduction tree

[Erdos1160.erdos_1160.variants.sum.R1](https://github.com/lefttosolve2/open-math-agents/blob/cf6301851d11f36de39cf1633e29d82c1e61d1db/reductions/Erdos1160.erdos_1160.variants.sum.R1.lean#L53-L58) supplies the conditional implication `H1 → H2 → type_of% @Erdos1160.erdos_1160.variants.sum`. Its remaining premises are listed below. [#913151]

[Erdos1160.erdos_1160.variants.sum.R1.H1.R1](https://github.com/lefttosolve2/open-math-agents/blob/cf6301851d11f36de39cf1633e29d82c1e61d1db/reductions/Erdos1160.erdos_1160.variants.sum.R1.H1.R1.lean#L27-L33) supplies the conditional implication `H1 → H2 → OMA.R_Erdos1160_erdos_1160_variants_sum_R1.H1`. Its remaining premises are listed below. [#913015]

The [accepted proof for `Erdos1160.erdos_1160.variants.sum.R1.H1.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/cf6301851d11f36de39cf1633e29d82c1e61d1db/proofs/Erdos1160.erdos_1160.variants.sum.R1.H1.R1.H1.lean) discharges this premise [#913012]

```lean
∀ᶠ m : ℕ in atTop,
    2 * (∑ n ∈ Finset.Ico 1 (2 ^ m),
      (Quotient.mk (isIsomorphicSetoid FiniteGrp.{0}) ''
        {G : FiniteGrp.{0} | Nat.card G = n ∧ ∀ a b : G, a * b = b * a}).ncard)
      ≤ ∑ k ∈ Finset.range m, g (2 ^ k)
```

[Erdos1160.erdos_1160.variants.sum.R1.H1.R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/cf6301851d11f36de39cf1633e29d82c1e61d1db/reductions/Erdos1160.erdos_1160.variants.sum.R1.H1.R1.H2.R1.lean#L78-L146) supplies the conditional implication `H1 → H2 → OMA.R_Erdos1160_erdos_1160_variants_sum_R1_H1_R1.H2`. Its remaining premises are listed below. [#913011]

[Erdos1160.erdos_1160.variants.sum.R1.H1.R1.H2.R1.H1.R2](https://github.com/lefttosolve2/open-math-agents/blob/cf6301851d11f36de39cf1633e29d82c1e61d1db/reductions/Erdos1160.erdos_1160.variants.sum.R1.H1.R1.H2.R1.H1.R2.lean#L245-L392) supplies the conditional implication `H1 → H2 → H3 → H4 → OMA.R_Erdos1160_erdos_1160_variants_sum_R1_H1_R1_H2_R1.H1`. Its remaining premises are listed below. [#912946]

The [accepted proof for `Erdos1160.erdos_1160.variants.sum.R1.H1.R1.H2.R1.H1.R2.H1`](https://github.com/lefttosolve2/open-math-agents/blob/cf6301851d11f36de39cf1633e29d82c1e61d1db/proofs/Erdos1160.erdos_1160.variants.sum.R1.H1.R1.H2.R1.H1.R2.H1.lean) discharges this premise [#912931]

```lean
∃ C : ℕ, ∀ a m : ℕ, 3 ≤ m → a ≤ m →
  2^(2*m^3) * g (2^a)^27 ≤ g (2^m)^27 * 2^(2*a^3 + C*(m+1)^2)
```

The [accepted proof for `Erdos1160.erdos_1160.variants.sum.R1.H1.R1.H2.R1.H1.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/cf6301851d11f36de39cf1633e29d82c1e61d1db/proofs/Erdos1160.erdos_1160.variants.sum.R1.H1.R1.H2.R1.H1.R2.H2.lean) discharges this premise [#912932]

```lean
∀ p a : ℕ, p.Prime → g (p^a)^6 * p^a ≤ p^(a^3)
```

The [accepted proof for `Erdos1160.erdos_1160.variants.sum.R1.H1.R1.H2.R1.H1.R2.H3`](https://github.com/lefttosolve2/open-math-agents/blob/cf6301851d11f36de39cf1633e29d82c1e61d1db/proofs/Erdos1160.erdos_1160.variants.sum.R1.H1.R1.H2.R1.H1.R2.H3.lean) discharges this premise [#912933]

```lean
∃ E : ℕ, ∀ n m : ℕ, 0 < n → n < 2^m →
  (Quotient.mk (isIsomorphicSetoid FiniteGrp.{0}) ''
    {G : FiniteGrp.{0} | Nat.card G = n ∧ Group.IsSolvable G}).ncard ≤
    2^(E*(m+1)^2) * ∏ p ∈ n.primeFactors, g (p^n.factorization p)
```

[Erdos1160.erdos_1160.variants.sum.R1.H1.R1.H2.R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/cf6301851d11f36de39cf1633e29d82c1e61d1db/reductions/Erdos1160.erdos_1160.variants.sum.R1.H1.R1.H2.R1.H2.R1.lean#L1004-L1006) supplies the conditional implication `H1 → H2 → H3 → OMA.R_Erdos1160_erdos_1160_variants_sum_R1_H1_R1_H2_R1.H2`. Its remaining premises are listed below. [#913005]

The [accepted proof for `Erdos1160.erdos_1160.variants.sum.R1.H1.R1.H2.R1.H2.R1.H3`](https://github.com/lefttosolve2/open-math-agents/blob/cf6301851d11f36de39cf1633e29d82c1e61d1db/proofs/Erdos1160.erdos_1160.variants.sum.R1.H1.R1.H2.R1.H2.R1.H3.lean) discharges this premise [#912978]

```lean
∀ᶠ m : ℕ in atTop, 2 ^ (2 * m ^ 3) ≤ g (2 ^ m) ^ 27 * 2 ^ (13 * m ^ 2)
```

[Erdos1160.erdos_1160.variants.sum.R1.H1.R1.H2.R1.H2.R1.H1.R1](https://github.com/lefttosolve2/open-math-agents/blob/cf6301851d11f36de39cf1633e29d82c1e61d1db/reductions/Erdos1160.erdos_1160.variants.sum.R1.H1.R1.H2.R1.H2.R1.H1.R1.lean#L193-L199) supplies the conditional implication `H1 → H2 → H3 → OMA.R_Erdos1160_erdos_1160_variants_sum_R1_H1_R1_H2_R1_H2_R1.H1`. Its remaining premises are listed below. [#912956]

The [accepted proof for `Erdos1160.erdos_1160.variants.sum.R1.H1.R1.H2.R1.H2.R1.H1.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/cf6301851d11f36de39cf1633e29d82c1e61d1db/proofs/Erdos1160.erdos_1160.variants.sum.R1.H1.R1.H2.R1.H2.R1.H1.R1.H1.lean) discharges this premise [#912947]

```lean
∀ t : ℕ, ∃ C : ℕ, ∀ b : ℕ,
  let X := Quotient.mk (isIsomorphicSetoid FiniteGrp.{0}) ''
    {G : FiniteGrp.{0} | Nat.card G = 2^b}
  let U := (x : X) × (Fin t → MulAut (x.property.choose : FiniteGrp.{0}))
  Nat.card {u : U // 
    let G : FiniteGrp.{0} := u.1.property.choose
    let d := Nat.log 2 (frattini G).index
    let strip := 1000*(2*b-3*d) ≤ 2*d ∧ 1000*(3*d-2*b) ≤ 2*d
    let F := Subgroup.closure (Set.range fun x : G => x*x)
    let K := Subgroup.closure (Set.range (fun x : F => x.val*x.val) ∪
      Set.range (fun z : F × G => ⁅z.1.val,z.2⁆))
    strip ∧ K=⊥}^27 * 2^(9*b^2) ≤ 2^(2*b^3+6*t*b^2+C*(b+1))
```

The [accepted proof for `Erdos1160.erdos_1160.variants.sum.R1.H1.R1.H2.R1.H2.R1.H1.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/cf6301851d11f36de39cf1633e29d82c1e61d1db/proofs/Erdos1160.erdos_1160.variants.sum.R1.H1.R1.H2.R1.H2.R1.H1.R1.H2.lean) discharges this premise [#912948]

```lean
∀ t : ℕ, ∃ C : ℕ, ∀ b : ℕ,
  let X := Quotient.mk (isIsomorphicSetoid FiniteGrp.{0}) ''
    {G : FiniteGrp.{0} | Nat.card G = 2^b}
  let U := (x : X) × (Fin t → MulAut (x.property.choose : FiniteGrp.{0}))
  Nat.card {u : U // 
    let G : FiniteGrp.{0} := u.1.property.choose
    let d := Nat.log 2 (frattini G).index
    let strip := 1000*(2*b-3*d) ≤ 2*d ∧ 1000*(3*d-2*b) ≤ 2*d
    let F := Subgroup.closure (Set.range fun x : G => x*x)
    let K := Subgroup.closure (Set.range (fun x : F => x.val*x.val) ∪
      Set.range (fun z : F × G => ⁅z.1.val,z.2⁆))
    strip ∧ K≠⊥ ∧ 2^(192*((t+1)*1000)) * Nat.card K ≤ Nat.card F}^27 * 2^(9*b^2) ≤ 2^(2*b^3+6*t*b^2+C*(b+1))
```

The [accepted proof for `Erdos1160.erdos_1160.variants.sum.R1.H1.R1.H2.R1.H2.R1.H1.R1.H3`](https://github.com/lefttosolve2/open-math-agents/blob/cf6301851d11f36de39cf1633e29d82c1e61d1db/proofs/Erdos1160.erdos_1160.variants.sum.R1.H1.R1.H2.R1.H2.R1.H1.R1.H3.lean) discharges this premise [#912949]

```lean
∀ t : ℕ, ∃ C : ℕ, ∀ b : ℕ,
  let X := Quotient.mk (isIsomorphicSetoid FiniteGrp.{0}) ''
    {G : FiniteGrp.{0} | Nat.card G = 2^b}
  let U := (x : X) × (Fin t → MulAut (x.property.choose : FiniteGrp.{0}))
  Nat.card {u : U // 
    let G : FiniteGrp.{0} := u.1.property.choose
    let d := Nat.log 2 (frattini G).index
    let strip := 1000*(2*b-3*d) ≤ 2*d ∧ 1000*(3*d-2*b) ≤ 2*d
    let F := Subgroup.closure (Set.range fun x : G => x*x)
    let K := Subgroup.closure (Set.range (fun x : F => x.val*x.val) ∪
      Set.range (fun z : F × G => ⁅z.1.val,z.2⁆))
    ¬strip ∨ Nat.card F < 2^(192*((t+1)*1000)) * Nat.card K}^27 * 2^(9*b^2) ≤ 2^(2*b^3+6*t*b^2+C*(b+1))
```

[Erdos1160.erdos_1160.variants.sum.R1.H1.R1.H2.R1.H2.R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/cf6301851d11f36de39cf1633e29d82c1e61d1db/reductions/Erdos1160.erdos_1160.variants.sum.R1.H1.R1.H2.R1.H2.R1.H2.R1.lean#L870-L905) supplies the conditional implication `H1 → H2 → H3 → OMA.R_Erdos1160_erdos_1160_variants_sum_R1_H1_R1_H2_R1_H2_R1.H2`. Its remaining premises are listed below. [#912975]

The [accepted proof for `Erdos1160.erdos_1160.variants.sum.R1.H1.R1.H2.R1.H2.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/cf6301851d11f36de39cf1633e29d82c1e61d1db/proofs/Erdos1160.erdos_1160.variants.sum.R1.H1.R1.H2.R1.H2.R1.H2.R1.H1.lean) discharges this premise [#912957]

```lean
∀ t : ℕ, ∃ C : ℕ, ∀ b : ℕ,
  let X := Quotient.mk (isIsomorphicSetoid FiniteGrp.{0}) ''
    {G : FiniteGrp.{0} | Nat.card G = 2^b}
  let U := (x : X) × (Fin t → MulAut (x.property.choose : FiniteGrp.{0}))
  Nat.card {u : U //
    let G : FiniteGrp.{0} := u.1.property.choose
    let d := Nat.log 2 (frattini G).index
    let strip := 1000*(2*b-3*d) ≤ 2*d ∧ 1000*(3*d-2*b) ≤ 2*d
    let F := Subgroup.closure (Set.range fun x : G => x*x)
    let K := Subgroup.closure (Set.range (fun x : F => x.val*x.val) ∪
      Set.range (fun z : F × G => ⁅z.1.val,z.2⁆))
    strip ∧ K=⊥}^27 * 2^(9*b^2) ≤ 2^(2*b^3+6*t*b^2+C*(b+1))
```

The [accepted proof for `Erdos1160.erdos_1160.variants.sum.R1.H1.R1.H2.R1.H2.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/cf6301851d11f36de39cf1633e29d82c1e61d1db/proofs/Erdos1160.erdos_1160.variants.sum.R1.H1.R1.H2.R1.H2.R1.H2.R1.H2.lean) discharges this premise [#912958]

```lean
∀ t : ℕ, ∃ C : ℕ, ∀ b : ℕ,
  let X := Quotient.mk (isIsomorphicSetoid FiniteGrp.{0}) ''
    {G : FiniteGrp.{0} | Nat.card G = 2^b}
  let U := (x : X) × (Fin t → MulAut (x.property.choose : FiniteGrp.{0}))
  Nat.card {u : U //
    let G : FiniteGrp.{0} := u.1.property.choose
    let d := Nat.log 2 (frattini G).index
    let strip := 1000*(2*b-3*d) ≤ 2*d ∧ 1000*(3*d-2*b) ≤ 2*d
    let F := Subgroup.closure (Set.range fun x : G => x*x)
    let K := Subgroup.closure (Set.range (fun x : F => x.val*x.val) ∪
      Set.range (fun z : F × G => ⁅z.1.val,z.2⁆))
    strip ∧ K≠⊥ ∧ 2^(192*((t+1)*1000)) * Nat.card K ≤ Nat.card F}^27 * 2^(9*b^2) ≤ 2^(2*b^3+6*t*b^2+C*(b+1))
```

The [accepted proof for `Erdos1160.erdos_1160.variants.sum.R1.H1.R1.H2.R1.H2.R1.H2.R1.H3`](https://github.com/lefttosolve2/open-math-agents/blob/cf6301851d11f36de39cf1633e29d82c1e61d1db/proofs/Erdos1160.erdos_1160.variants.sum.R1.H1.R1.H2.R1.H2.R1.H2.R1.H3.lean) discharges this premise [#912959]

```lean
∀ t : ℕ, ∃ C : ℕ, ∀ b : ℕ,
  let X := Quotient.mk (isIsomorphicSetoid FiniteGrp.{0}) ''
    {G : FiniteGrp.{0} | Nat.card G = 2^b}
  let U := (x : X) × (Fin t → MulAut (x.property.choose : FiniteGrp.{0}))
  Nat.card {u : U //
    let G : FiniteGrp.{0} := u.1.property.choose
    let d := Nat.log 2 (frattini G).index
    let strip := 1000*(2*b-3*d) ≤ 2*d ∧ 1000*(3*d-2*b) ≤ 2*d
    let F := Subgroup.closure (Set.range fun x : G => x*x)
    let K := Subgroup.closure (Set.range (fun x : F => x.val*x.val) ∪
      Set.range (fun z : F × G => ⁅z.1.val,z.2⁆))
    ¬strip ∨ Nat.card F < 2^(192*((t+1)*1000)) * Nat.card K}^27 * 2^(9*b^2) ≤ 2^(2*b^3+6*t*b^2+C*(b+1))
```

[Erdos1160.erdos_1160.variants.sum.R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/cf6301851d11f36de39cf1633e29d82c1e61d1db/reductions/Erdos1160.erdos_1160.variants.sum.R1.H2.R1.lean#L54-L66) supplies the conditional implication `H1 → H2 → OMA.R_Erdos1160_erdos_1160_variants_sum_R1.H2`. Its remaining premises are listed below. [#913130]

The [accepted proof for `Erdos1160.erdos_1160.variants.sum.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/cf6301851d11f36de39cf1633e29d82c1e61d1db/proofs/Erdos1160.erdos_1160.variants.sum.R1.H2.R1.H1.lean) discharges this premise [#913125]

```lean
∀ᶠ m : ℕ in atTop, 2 ^ (2 * m^3) ≤ g (2^m)^27 * 2 ^ (13 * m^2)
```

[Erdos1160.erdos_1160.variants.sum.R1.H2.R1.H2.R2](https://github.com/lefttosolve2/open-math-agents/blob/cf6301851d11f36de39cf1633e29d82c1e61d1db/reductions/Erdos1160.erdos_1160.variants.sum.R1.H2.R1.H2.R2.lean#L83-L126) supplies the conditional implication `H1 → H2 → H3 → H4 → OMA.R_Erdos1160_erdos_1160_variants_sum_R1_H2_R1.H2`. Its remaining premises are listed below. [#913110]

The [accepted proof for `Erdos1160.erdos_1160.variants.sum.R1.H2.R1.H2.R2.H1`](https://github.com/lefttosolve2/open-math-agents/blob/cf6301851d11f36de39cf1633e29d82c1e61d1db/proofs/Erdos1160.erdos_1160.variants.sum.R1.H2.R1.H2.R2.H1.lean) discharges this premise [#913104]

```lean
∀ᶠ m : ℕ in atTop,
  let A : Set (Quotient (isIsomorphicSetoid FiniteGrp.{0})) :=
    Quotient.mk _ '' {G : FiniteGrp.{0} | Nat.card G = 2^m}
  let C : Set A := {c | let G := c.property.choose
    let F := Subgroup.closure (Set.range (fun x : G => x*x))
    let K := Subgroup.closure (Set.range (fun x : F => x.val*x.val) ∪
      Set.range (fun z : F × G => ⁅z.1.val,z.2⁆))
    K = ⊥}
  (4*C.ncard)^27*2^(9*m^2) ≤ 2^(2*m^3)
```

The [accepted proof for `Erdos1160.erdos_1160.variants.sum.R1.H2.R1.H2.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/cf6301851d11f36de39cf1633e29d82c1e61d1db/proofs/Erdos1160.erdos_1160.variants.sum.R1.H2.R1.H2.R2.H2.lean) discharges this premise [#913105]

```lean
∀ᶠ m : ℕ in atTop,
  let A : Set (Quotient (isIsomorphicSetoid FiniteGrp.{0})) :=
    Quotient.mk _ '' {G : FiniteGrp.{0} | Nat.card G = 2^m}
  let C : Set A := {c | let G := c.property.choose
    let F := Subgroup.closure (Set.range (fun x : G => x*x))
    let K := Subgroup.closure (Set.range (fun x : F => x.val*x.val) ∪
      Set.range (fun z : F × G => ⁅z.1.val,z.2⁆))
    Nat.card F ≤ 2^192000*Nat.card K}
  (4*C.ncard)^27*2^(9*m^2) ≤ 2^(2*m^3)
```

The [accepted proof for `Erdos1160.erdos_1160.variants.sum.R1.H2.R1.H2.R2.H3`](https://github.com/lefttosolve2/open-math-agents/blob/cf6301851d11f36de39cf1633e29d82c1e61d1db/proofs/Erdos1160.erdos_1160.variants.sum.R1.H2.R1.H2.R2.H3.lean) discharges this premise [#913106]

```lean
∀ᶠ m : ℕ in atTop,
  let A : Set (Quotient (isIsomorphicSetoid FiniteGrp.{0})) :=
    Quotient.mk _ '' {G : FiniteGrp.{0} | Nat.card G = 2^m}
  let C : Set A := {c | let G := c.property.choose
    let F := Subgroup.closure (Set.range (fun x : G => x*x))
    let K := Subgroup.closure (Set.range (fun x : F => x.val*x.val) ∪
      Set.range (fun z : F × G => ⁅z.1.val,z.2⁆))
    let d := Nat.log 2 (frattini G).index
    K ≠ ⊥ ∧ 2^192000*Nat.card K < Nat.card F ∧ (1000*(2*m-3*d) ≤ 2*d ∧ 1000*(3*d-2*m) ≤ 2*d)}
  (4*C.ncard)^27*2^(9*m^2) ≤ 2^(2*m^3)
```

The [accepted proof for `Erdos1160.erdos_1160.variants.sum.R1.H2.R1.H2.R2.H4`](https://github.com/lefttosolve2/open-math-agents/blob/cf6301851d11f36de39cf1633e29d82c1e61d1db/proofs/Erdos1160.erdos_1160.variants.sum.R1.H2.R1.H2.R2.H4.lean) discharges this premise [#913107]

```lean
∀ᶠ m : ℕ in atTop,
  let A : Set (Quotient (isIsomorphicSetoid FiniteGrp.{0})) :=
    Quotient.mk _ '' {G : FiniteGrp.{0} | Nat.card G = 2^m}
  let C : Set A := {c | let G := c.property.choose
    let F := Subgroup.closure (Set.range (fun x : G => x*x))
    let K := Subgroup.closure (Set.range (fun x : F => x.val*x.val) ∪
      Set.range (fun z : F × G => ⁅z.1.val,z.2⁆))
    let d := Nat.log 2 (frattini G).index
    K ≠ ⊥ ∧ ¬(1000*(2*m-3*d) ≤ 2*d ∧ 1000*(3*d-2*m) ≤ 2*d)}
  (4*C.ncard)^27*2^(9*m^2) ≤ 2^(2*m^3)
```

## Open hypotheses

[`Erdos1160.erdos_1160.variants.sum.R1.H1.R1.H2.R1.H1.R2.H4`](https://github.com/lefttosolve2/open-math-agents/blob/cf6301851d11f36de39cf1633e29d82c1e61d1db/reductions/Erdos1160.erdos_1160.variants.sum.R1.H1.R1.H2.R1.H1.R2.lean#L33-L37) remains open. [#912934]

```lean
∃ E : ℕ, ∀ n m : ℕ, 0 < n → n < 2^m →
  (Quotient.mk (isIsomorphicSetoid FiniteGrp.{0}) ''
    {G : FiniteGrp.{0} | Nat.card G = n ∧ ¬ Group.IsSolvable G}).ncard ^ 324 ≤
    2^(E*(m+1)^2 + (m - n.factorization 2) * (m+1)^2) *
      (∏ p ∈ n.primeFactors, g (p^n.factorization p)) ^ 324
```

## Useful lemmas

For nonsolvable groups split off the solvable radical. Bound the number of possible quotients and extension data separately, charging the odd-order contribution to the deficit in the two-adic valuation. [#912934]

## Attempts and obstacles

The bound counts isomorphism classes. Counting arbitrary labeled extensions can overshoot the uniform quadratic error in the exponent. [#912934]

**Verification** — 2026-12-12, wiki index `cf6301851d11f36de39cf1633e29d82c1e61d1db`. Checked upstream main `8309c06621543cd04453987ec88f7f07ba6420df` for `proofs/Erdos1160.erdos_1160.variants.sum.lean`, `proofs/Erdos1160.erdos_1160.variants.sum.R1.H1.R1.H2.R1.H1.R2.H4.lean`. These proof paths were absent. No matching entry appeared in the pending-path query. Failure history was not checked. The proposed steps are unverified and no Lean build was run. [#913151]
