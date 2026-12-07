# Babai–Seress Conjecture (Conjecture 1.5)

**Left to Solve ID** `BabaiSeressConjectures.babai_seress_conjecture_alternating`

**Babai–Seress Conjecture (Conjecture 1.5)**: There exists an absolute constant $C$ such
that the diameter of the alternating group $A_n$ satisfies
$$\operatorname{diam}(A_n) \leq n^C.$$ [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/DiameterSimpleFiniteGroups.lean#L156) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/BabaiSeressConjectures.babai_seress_conjecture_alternating)

## Reduction and accepted work

The selected conditional route is listed below. Proved local lemmas include [OMA.R_BabaiSeressConjectures_babai_seress_conjecture_alternating_R1.word_insert_subst](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/reductions/BabaiSeressConjectures.babai_seress_conjecture_alternating.R1.lean#L100-L115): Generator-substitution lemma: if `g₀` can be written as a symmetric word of length `≤ L₀` in `S` (with `1 ≤ L₀`), then any symmetric word of length `≤ L₁` in `insert g₀ S` expands to a symmetric word of length `≤ L₁ * L₀` in `S` . [R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/BabaiSeressConjectures.babai_seress_conjecture_alternating.R1.lean)

The selected route lists its open inputs below.

## Remaining Lean goal

- `BabaiSeressConjectures.babai_seress_conjecture_alternating.R1.H1` · [Lean declaration 804315](https://wiki.lefttosolve.com/api/decl/804315).

```lean
∃ C₁ N₁ : ℕ, ∀ n : ℕ, N₁ ≤ n → ∀ S : Set (alternatingGroup (Fin n)), Subgroup.closure S = ⊤ → ∃ l : List (alternatingGroup (Fin n)), (∀ s ∈ l, s ∈ S ∨ s⁻¹ ∈ S) ∧ l.length ≤ n ^ C₁ ∧ l.prod ≠ 1 ∧ 3 * (l.prod : Equiv.Perm (Fin n)).support.card ≤ n
```

- `BabaiSeressConjectures.babai_seress_conjecture_alternating.R1.H2` · [Lean declaration 804316](https://wiki.lefttosolve.com/api/decl/804316).

```lean
∃ K C₂ N₂ : ℕ, 1 ≤ K ∧ ∀ n : ℕ, N₂ ≤ n → ∀ S' : Set (alternatingGroup (Fin n)), Subgroup.closure S' = ⊤ → (∃ g₀ ∈ S', g₀ ≠ 1 ∧ 3 * (g₀ : Equiv.Perm (Fin n)).support.card ≤ n) → ∃ l : List (alternatingGroup (Fin n)), (∀ s ∈ l, s ∈ S' ∨ s⁻¹ ∈ S') ∧ l.length ≤ n ^ C₂ ∧ l.prod ≠ 1 ∧ (l.prod : Equiv.Perm (Fin n)).support.card ≤ K
```

## Proof lead

For H1 seek a polynomial-length word producing a nonidentity element supported on at most n/3 points, with constants independent of the generating set. For H2 iterate support-reducing commutators from the supplied small-support element and prove a uniform polynomial word-length bound until support is bounded by K. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/BabaiSeressConjectures.babai_seress_conjecture_alternating.lean`, `proofs/BabaiSeressConjectures.babai_seress_conjecture_alternating.R1.H1.lean`, `proofs/BabaiSeressConjectures.babai_seress_conjecture_alternating.R1.H2.lean`. The checks use the indexed declarations and exact proof paths in the supplied upstream tree snapshot; full source files were not downloaded. Pending submissions and desk availability were not checked. No reuse proof is proposed and oma.sh check was not run. [Frontier](https://wiki.lefttosolve.com/api/frontier/BabaiSeressConjectures.babai_seress_conjecture_alternating)
