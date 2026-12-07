# The Oberwolfach problem (Ringel 1967).

**Left to Solve ID** `AlspachConjecture.alspach_conjecture.variants.oberwolfach`

The target asks for a decomposition of a complete graph into copies of a prescribed two-regular graph, with explicit exceptions and triangle-based branches. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/AlspachConjecture.lean#L183) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/AlspachConjecture.alspach_conjecture.variants.oberwolfach)

## Reduction and accepted work

`AlspachConjecture.alspach_conjecture.variants.oberwolfach.R1` has conditional conclusion `H1 → H2 → type_of% @AlspachConjecture.alspach_conjecture.variants.oberwolfach`. `AlspachConjecture.alspach_conjecture.variants.oberwolfach.R1.H2.R1` has conditional conclusion `H1 → H2 → OMA.R_AlspachConjecture_alspach_conjecture_variants_oberwolfach_R1.H2`. The accepted sibling `AlspachConjecture.alspach_conjecture.variants.oberwolfach.R1.H1` proves `OMA.R_AlspachConjecture_alspach_conjecture_variants_oberwolfach_R1.H1`. Its role: Walecki's theorem: for odd `n ≥ 3`, `K_n` decomposes into `(n - 1)/2` Hamilton cycles. [R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/AlspachConjecture.alspach_conjecture.variants.oberwolfach.R1.lean) → [R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/AlspachConjecture.alspach_conjecture.variants.oberwolfach.R1.H2.R1.lean)

Accepted proof files on this route include [R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/AlspachConjecture.alspach_conjecture.variants.oberwolfach.R1.H1.lean).

## Remaining Lean goal

- `AlspachConjecture.alspach_conjecture.variants.oberwolfach.R1.H2.R1.H1` · [Lean declaration 801093](https://wiki.lefttosolve.com/api/decl/801093).

```lean
∀ (n : ℕ), Odd n → 7 ≤ n → ∀ (F : SimpleGraph (Fin n)) [DecidableRel F.Adj], (∀ v, F.degree v = 2) → IsEmpty (F ≃g oberwolfachException9) → IsEmpty (F ≃g oberwolfachException11) → IsEmpty (F ≃g cycleGraph n) → (∃ a b c : Fin n, F.Adj a b ∧ F.Adj b c ∧ F.Adj c a) → ∃ D : Fin ((n - 1) / 2) → SimpleGraph (Fin n), (∀ i, Nonempty (D i ≃g F)) ∧ ∀ u v, (completeGraph (Fin n)).Adj u v ↔ ∃! i, (D i).Adj u v
```
- `AlspachConjecture.alspach_conjecture.variants.oberwolfach.R1.H2.R1.H2` · [Lean declaration 801094](https://wiki.lefttosolve.com/api/decl/801094).

```lean
∀ (n : ℕ), Odd n → 7 ≤ n → ∀ (F : SimpleGraph (Fin n)) [DecidableRel F.Adj], (∀ v, F.degree v = 2) → IsEmpty (F ≃g oberwolfachException9) → IsEmpty (F ≃g oberwolfachException11) → IsEmpty (F ≃g cycleGraph n) → (∀ a b c : Fin n, F.Adj a b → F.Adj b c → ¬ F.Adj c a) → ∃ D : Fin ((n - 1) / 2) → SimpleGraph (Fin n), (∀ i, Nonempty (D i ≃g F)) ∧ ∀ u v, (completeGraph (Fin n)).Adj u v ↔ ∃! i, (D i).Adj u v
```

## Proof lead

Decompose the two-regular graph into cycles and construct edge-disjoint copies covering K_n, splitting triangle-containing and triangle-free cases. Preserve the two exceptional isomorphism exclusions and the unique-edge coverage clause; an asymptotic existence theorem would leave finite orders. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/AlspachConjecture.alspach_conjecture.variants.oberwolfach.lean`, `proofs/AlspachConjecture.alspach_conjecture.variants.oberwolfach.R1.H2.R1.H1.lean`, `proofs/AlspachConjecture.alspach_conjecture.variants.oberwolfach.R1.H2.R1.H2.lean`. The checks cover the indexed declarations and exact proof paths. [Frontier](https://wiki.lefttosolve.com/api/frontier/AlspachConjecture.alspach_conjecture.variants.oberwolfach)
