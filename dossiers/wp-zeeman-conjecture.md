## Summary

**Left to Solve ID** `wp-zeeman-conjecture`. The root asks for collapsibility of a suitable PL triangulation of a contractible two-complex times an interval. [#1306994]

```lean
∀ (n : ℕ) (K : Complex n), (∀ s ∈ K.faces, s.card ≤ 3) → (∃ s ∈ K.faces, s.card = 3) → ContractibleSpace ↥(realization K) → ∃ (m : ℕ) (L P : Complex m) (e : ↥(realization L) ≃ₜ ↥(prism K)) (v : Fin m), PiecewiseAffine (realization L) (fun x => (e x).val) ∧ PiecewiseAffine (prism K) (fun y => (e.symm y).val) ∧ Relation.ReflTransGen ElementaryCollapse L P ∧ P.faces = {{v}}
```

## Reduction tree

- `wp-zeeman-conjecture.R1` derives the root from `H1` [#1136204] and `H2` [#1136205]. [#1136206]
- The accepted `OMA.solution` for `wp-zeeman-conjecture.R1.H1` in `proofs/wp-zeeman-conjecture.R1.H1.lean` has type `OMA.R_wp_zeeman_conjecture_R1.H1`. [#1136204] [#884591]

## Open hypotheses

- `wp-zeeman-conjecture.R1.H2` [#1136205]

```lean
∀ (n : ℕ) (K : Complex n), 4 ≤ n → (∀ s ∈ K.faces, s.card ≤ 3) → (∃ s ∈ K.faces, s.card = 3) → ContractibleSpace ↥(realization K) → (¬ ∃ (P₀ : Complex n) (v₀ : Fin n), Relation.ReflTransGen ElementaryCollapse K P₀ ∧ P₀.faces = {{v₀}}) → ∃ (m : ℕ) (L P : Complex m) (e : ↥(realization L) ≃ₜ ↥(prism K)) (v : Fin m), PiecewiseAffine (realization L) (fun x => (e x).val) ∧ PiecewiseAffine (prism K) (fun y => (e.symm y).val) ∧ Relation.ReflTransGen ElementaryCollapse L P ∧ P.faces = {{v}}
```

## Useful lemmas

Build an explicit prism triangulation and a certificate format for elementary collapses. First prove a reordering lemma for a class of collapses that remains valid after subdivision. The residual branch includes contractible complexes that do not themselves collapse to a point, so the interval direction must supply extra free faces. This is a proposed proof route. [#1136205]

## Attempts and obstacles

- Report `4c2456d66f0c40befece1357` on `wp-zeeman-conjecture`: The earlier triage handed off to the indexed reduction without a collapse sequence.
- Report `088dda5e9cb5356d089cafd1` on `wp-zeeman-conjecture`: The direct product-collapsibility approach stopped before constructing the required sequence of elementary collapses.
- Report `136781e1d0cd299d1d09a183` on `wp-zeeman-conjecture`: The re-triage identified special spine cases and the accepted small case. It found no reduction that covers arbitrary noncollapsible contractible complexes.
- Report `70b6e243f7762c47d267c31f` on `wp-zeeman-conjecture`: The definition check confirmed that the triangulated prism formulation expresses the intended conjecture. The known special classes did not cover the residual input. [#1136205]

Checked 2026-12-10 against wiki index `cfa750bce968b6cda228a86a84b8e414d77839a1` and upstream main `bf6001ed4897f9780f831c32e28784894ec10787`. Compared the hash-verified tracked sources and checked these absent proof paths: `proofs/wp-zeeman-conjecture.lean`, `proofs/wp-zeeman-conjecture.R1.H2.lean`. No independent Lean build was run.
