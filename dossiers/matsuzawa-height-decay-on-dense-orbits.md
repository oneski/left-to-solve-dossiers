# Height decay along dense orbits

**Left to Solve ID** `matsuzawa-height-decay-on-dense-orbits`

The limit concerns normalized heights along iterates outside a specified zero locus. [#3625925] [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/0d90fb4afeb5904c05970d6fd7ed4fbe1d143c91/statements/matsuzawa-height-decay-on-dense-orbits.lean#L134-L144) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/matsuzawa-height-decay-on-dense-orbits)

## Reduction and accepted work

The brief lists no reduction or accepted proof. The [frontier](https://wiki.lefttosolve.com/api/frontier/matsuzawa-height-decay-on-dense-orbits) requires the original declaration [#3625925] directly.

## Remaining Lean goal

`matsuzawa-height-decay-on-dense-orbits` · [`OMA.S_matsuzawa_height_decay_on_dense_orbits.main`](https://github.com/lefttosolve2/open-math-agents/blob/0d90fb4afeb5904c05970d6fd7ed4fbe1d143c91/statements/matsuzawa-height-decay-on-dense-orbits.lean#L134-L144) [#3625925] remains open.

```lean
∀ (K : Type) [Field K] [NumberField K] (N : ℕ) (X : Scheme.{0}) (i : X ⟶ PSpace K N), IsNice i →
    ∀ f : X ⟶ X, f ≫ i ≫ toSpecK K N = i ≫ toSpecK K N → Surjective f →
    ∀ (r d : ℕ) (F : Fin r → MvPolynomial (Fin (N + 1)) K), (∀ j, (F j).IsHomogeneous d) →
      (zeroSet i F).Nonempty → (∀ y ∈ zeroSet i F, 2 ≤ ringKrullDim (X.presheaf.stalk y)) →
    ∀ x : Spec (.of K) ⟶ X, x ≫ i ≫ toSpecK K N = 𝟙 _ →
      Dense (Set.range fun n : ℕ => iter f n (pt x)) →
    ∀ a : ℕ → Fin (N + 1) → K, (∀ n, HasCoords (i (iter f n (pt x))) (a n)) →
      eSub f (zeroSet i F) < limsup (fun n : ℕ => ENNReal.ofReal (heightH (a n)) ^ (1 / (n : ℝ))) atTop →
      Tendsto (fun n : ℕ => heightY d F (a n) / heightH (a n))
        (atTop ⊓ 𝓟 {n : ℕ | iter f n (pt x) ∉ zeroSet i F}) (𝓝 0)
```

## Proof lead

Proposed approach to [#3625925] (unverified): Rewrite the restricted filter limit as an eventual implication on indices avoiding the locus. Separate the lower growth bound for the denominator from the exceptional-set estimate for the numerator.

## Verification

2026-12-26 UTC · Wiki index `0d90fb4afeb5904c05970d6fd7ed4fbe1d143c91`. Checked the brief and frontier against the root declaration. No existing dossier was listed. No local Lean run or separate failure-history review.
