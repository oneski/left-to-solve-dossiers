# Cohen–Lenstra Heuristic (Imaginary Quadratic Case, $u = 0$)

**Left to Solve ID** `CohenLenstraHeuristics.cohen_lenstra_imaginary_quadratic_p_sylow_conjecture`

## Summary

The distribution of odd-primary class groups of imaginary quadratic fields should converge to the given Cohen–Lenstra weights. [Pinned root](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/CohenLenstraHeuristics.lean#L83) [Wiki problem](https://wiki.lefttosolve.com/api/problem/CohenLenstraHeuristics.cohen_lenstra_imaginary_quadratic_p_sylow_conjecture)

```lean
theorem cohen_lenstra_imaginary_quadratic_p_sylow_conjecture (p : ℕ) [Fact p.Prime] (hp : p ≠ 2)
    (G : Type*) [CommGroup G] [Fintype G] (hG : IsPGroup p G) :
    Filter.Tendsto
      (fun X : ℕ =>
        (((imagQuadRadicandsUpTo X).filter (HasQuadPSylowIso p G)).card : ℝ) /
          ((imagQuadRadicandsUpTo X).card : ℝ))
      Filter.atTop (nhds (cohenLenstraWeight p 0 G))
```

## Reduction tree

- `CohenLenstraHeuristics.cohen_lenstra_imaginary_quadratic_p_sylow_conjecture.R2` derives `CohenLenstraHeuristics.cohen_lenstra_imaginary_quadratic_p_sylow_conjecture` from its inputs. [#838419] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/CohenLenstraHeuristics.cohen_lenstra_imaginary_quadratic_p_sylow_conjecture.R2.lean#L125-L135)

## Open hypotheses

[Current frontier](https://wiki.lefttosolve.com/api/frontier/CohenLenstraHeuristics.cohen_lenstra_imaginary_quadratic_p_sylow_conjecture)

- `CohenLenstraHeuristics.cohen_lenstra_imaginary_quadratic_p_sylow_conjecture.R2.H1` is indexed open. [#838415] [Exact Lean goal](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/CohenLenstraHeuristics.cohen_lenstra_imaginary_quadratic_p_sylow_conjecture.R2.lean#L21-L29) The mean number of surjections from the full class group to a fixed
finite abelian p-group tends to one.

```lean
∀ (p : ℕ) [Fact p.Prime], p ≠ 2 → ∀ (B : CommGrpCat.{0}), Finite B → IsPGroup p B → Tendsto (fun X => (∑ d : ↥(imagQuadRadicandsUpTo X), letI : Fact (Squarefree (d : ℤ)) := ⟨(Finset.mem_filter.mp d.property).2.1⟩ letI : Fact ((d : ℤ) ≠ 1) := ⟨by have h := (Finset.mem_Icc.mp (Finset.mem_filter.mp d.property).1).2 omega⟩ (Nat.card {f : ClassGroup (𝓞 (QuadraticAlgebra ℚ (d : ℤ) 0)) →* B // Function.Surjective f} : ℝ)) / (imagQuadRadicandsUpTo X).card) atTop (nhds 1)
```

## Useful lemmas

- Accepted proof for `CohenLenstraHeuristics.cohen_lenstra_imaginary_quadratic_p_sylow_conjecture.R2.H2`. [#13359] [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/proofs/CohenLenstraHeuristics.cohen_lenstra_imaginary_quadratic_p_sylow_conjecture.R2.H2.lean#L2279-L2281) Approximate the indicator for a Sylow isomorphism type above and below using finitely many counts of ordinary quotient maps. The same list and coefficients must work for every finite abelian source group.

## Attempts and obstacles

- 2026-12-09 known barrier. reduction merged on main; open step remains [Failure history](https://wiki.lefttosolve.com/api/failures?target=CohenLenstraHeuristics.cohen_lenstra_imaginary_quadratic_p_sylow_conjecture)

### Proof lead

The remaining input is convergence to one of each finite abelian p-group surjection moment. First express the summand as a count of surjections from the p-primary quotient of the class group, and prove the equality via annihilation of prime-to-p elements. For small B, match exact class-field counts to the indexed set of squarefree radicands and its denominator. The general theorem needs that count uniformly over the discriminant range for each fixed B. This is a proposed approach.

### Verification

Checked 2026-12-09 against wiki index `6b0658b70e2ecb29d81e8b29ceff156f30b508ba` and upstream main `62f5512761de50b128033827dc9056b2fbf014c1`. The root and displayed frontier proof paths were absent on that main revision: `proofs/CohenLenstraHeuristics.cohen_lenstra_imaginary_quadratic_p_sylow_conjecture.lean`, `proofs/CohenLenstraHeuristics.cohen_lenstra_imaginary_quadratic_p_sylow_conjecture.R2.H1.lean`. The exact goals were checked against their Lean declaration records. No new Lean proof or computation was run.
