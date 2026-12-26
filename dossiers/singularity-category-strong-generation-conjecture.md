# Strong generation inside a singularity category

**Left to Solve ID** `singularity-category-strong-generation-conjecture`

For a Noetherian local ring, show that a nonzero triangulated retract-closed subcategory generated in finitely many steps by one object is the entire singularity category. [#3619816] [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/0d90fb4afeb5904c05970d6fd7ed4fbe1d143c91/statements/singularity-category-strong-generation-conjecture.lean#L136-L143) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/singularity-category-strong-generation-conjecture)

## Reduction and accepted work

The frontier goes directly to [#3619816]. The brief lists no reduction or accepted proof.

## Remaining Lean goal

The sole open leaf is `singularity-category-strong-generation-conjecture`, [`OMA.S_singularity_category_strong_generation_conjecture.main`](https://github.com/lefttosolve2/open-math-agents/blob/0d90fb4afeb5904c05970d6fd7ed4fbe1d143c91/statements/singularity-category-strong-generation-conjecture.lean#L136-L143) [#3619816].

```lean
∀ (R : Type u) [CommRing R] [IsNoetherianRing R] [IsLocalRing R] [HasDerivedCategory.{w} (FGModuleCat.{u} R)] (T : ObjectProperty (SingularityCategory.{w} R)) [T.IsTriangulated] [T.IsStableUnderRetracts], (∃ X, T X ∧ ¬ IsZero X) → (∃ G, T G ∧ ∃ k : ℕ, T = (ObjectProperty.singleton G).triangEnvelopeIter k) → T = ⊤
```

## Proof lead

Proposed step (unverified) — Work contrapositively with a proper nonzero T. For each proposed G seek objects in T admitting arbitrarily long nonzero composites of maps invisible to all shifts of G. First prove a vanishing bound for such composites by induction on triangEnvelopeIter, including retracts.

## Verification

Checked the wiki brief and frontier on 2026-12-26 at index `0d90fb4afeb5904c05970d6fd7ed4fbe1d143c91`. The brief showed no existing dossier. Status comes from indexed declarations. Failure history was unavailable in the brief. No local Lean run.
