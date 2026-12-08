# O-minimal structures with a trans-exponential function

**Left to Solve ID** `wp-o-minimal`

## Summary

Open problem (Wikipedia): does there exist an o-minimal first order theory with a
trans-exponential (rapid growth) function?

Conventions:
* As in the standard formulation of this question (the known o-minimal structures with rapid
growth are expansions of the real field), we ask for an o-minimal expansion of the ordered
field `ℝ`. Structures are given in van den Dries' set form: a family `D n` of subsets of `ℝⁿ`
(the definable sets, parameters allowed) that is a Boolean algebra in each `n`, is closed under
`A ↦ A × ℝ`, `A ↦ ℝ × A` and the projection `ℝⁿ⁺¹ → ℝⁿ` forgetting the last coordinate,
contains the diagonals `{x | xᵢ = xⱼ}`, every singleton of `ℝ`, the order `{x | x₀ < x₁}` and the
graphs of `+` and `·`. It is o-minimal if every set in `D 1` is a finite union of points and
open intervals (possibly unbounded).
* A function `f : ℝ → ℝ` is definable if its graph is in `D 2`, and trans-exponential if it
eventually exceeds every finite iterate of `exp`.
* The source asks a yes/no question; `main` states the answer yes, and a disproof would answer
no.

Repository problem ID: `wp-o-minimal`. [Wiki problem](https://wiki.lefttosolve.com/problem/wp-o-minimal) · [Pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/8cd13c46b8e7a359dd0fcc51d7afb2a378f0f8b3/statements/wp-o-minimal.lean). The exact formal target below controls the scope.

## Reduction tree

The checked wiki record has one statement file and one open public root theorem, `OMA.S_wp_o_minimal.main` [#1220060]. There is no indexed reduction route: the open leaf is the root `wp-o-minimal` itself. Proving this declaration would settle the indexed target directly.

The complete pinned upstream trees contain neither `proofs/wp-o-minimal.lean` nor a proof descendant with prefix `wp-o-minimal.`, and contain no corresponding reduction file or descendant. No accepted proof is attributed to this route on that evidence.

## Open hypotheses

- Exact open node: `wp-o-minimal`; declaration [`OMA.S_wp_o_minimal.main`](https://github.com/lefttosolve2/open-math-agents/blob/b56f7b7c224a079c0d7aa4a41e2985628bc5e8bb/statements/wp-o-minimal.lean#L49-L54) [#1220060]. It is an open goal, not a proved lemma.

The complete root type, with its quantifiers and bounds, is:

```lean
∃ (D : ∀ n : ℕ, Set (Set (Fin n → ℝ))) (f : ℝ → ℝ),
      IsExpansionOfRealField D ∧ IsOMinimal D ∧
      {x : Fin 2 → ℝ | f (x 0) = x 1} ∈ D 2 ∧
      ∀ k : ℕ, ∀ᶠ t in Filter.atTop, Real.exp^[k] t < f t
```

Names in this type are interpreted in the source namespace and context of `OMA.S_wp_o_minimal`. [Full definitions and imports](https://github.com/lefttosolve2/open-math-agents/blob/8cd13c46b8e7a359dd0fcc51d7afb2a378f0f8b3/statements/wp-o-minimal.lean).

## Useful lemmas

- `OMA.S_wp_o_minimal.IsExpansionOfRealField` [#1220058]: `D` is (the family of definable sets of) a structure expanding the ordered field `ℝ`.
- `OMA.S_wp_o_minimal.IsOMinimal` [#1220059]: O-minimality: every definable subset of `ℝ` is a finite union of points and open
intervals.

**Proposed mathematical lead (unverified).** Construct a family of definable sets closed under the operations in IsExpansionOfRealField and prove its one-dimensional sets have finitely many interval components. The candidate function must eventually dominate each fixed iterate of exp; simply adjoining an arbitrary fast function does not preserve o-minimality.

This is a suggested proof route, not an accepted reduction or a verified reuse match. No downloaded `OMA.solution` was compared or checked.

## Attempts and obstacles

The read-only failed-attempt lookup returned no recorded attempts for this exact target. This is not evidence that no one has tried it. No Lean proof, computation, or reuse candidate was tested for this dossier.

The proposed lead above still requires its stated mathematical bridge; this dossier supplies no proof of that bridge. Desk availability and pending submissions were not checked.

### Verification

Checked 2026-12-08. Wiki index commit `b56f7b7c224a079c0d7aa4a41e2985628bc5e8bb` (index build `2026-12-08T21:02:27.338Z`); the current problem, absent-dossier, and failed-attempt records were read through the shared limiter. The direct-root check used `direct_row` from the scratch verification helper, including open status, unique public theorem, and exact statement path.

Upstream revision `8cd13c46b8e7a359dd0fcc51d7afb2a378f0f8b3`: checked the complete proof and reduction trees for the exact root paths `proofs/wp-o-minimal.lean` and `reductions/wp-o-minimal.lean` and descendant paths under the problem prefix; none were present. The bytes of `statements/wp-o-minimal.lean` matched its Git blob entry in the pinned upstream statement tree. The quoted type comes from those verified bytes; declaration citations come from the wiki record. These two revisions are recorded separately. No wiki claim or submission was made.
