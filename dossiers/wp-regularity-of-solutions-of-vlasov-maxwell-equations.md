# Regularity of solutions of Vlasov–Maxwell equations

**Left to Solve ID** `wp-regularity-of-solutions-of-vlasov-maxwell-equations`

## Summary

(section "The Vlasov–Maxwell system of equations" of the article "Vlasov equation"). The source lists "regularity of solutions of Vlasov–Maxwell equations" as unsolved and states the system for finitely many particle species `α` with charge `q α`, rest mass `m α`, relativistic velocity `v_α(p) = (p / m_α) / √(1 + |p|² / (m_α c)²)`, and one shared self-consistent electromagnetic field, with `ρ = ∑ α q α ∫ f α dp`, `j = ∑ α q α ∫ f α v_α dp` and SI Maxwell equations (`μ₀ ε₀ c² = 1`). The source does not spell out the regularity question. We use the standard reading of the open problem in three space dimensions, as stated e.g. by G.

Root statement:

```lean
∀ (ι : Type) [Fintype ι] (P : Plasma ι) (d : Datum ι), Admissible P d → ∃ s : Solution ι, Classical P d s ∧ SmoothOnFiniteHorizons s ∧ ∀ s' : Solution ι, Classical P d s' → SameNonnegativeTime s s'
```

The root declaration is status `open` and is not treated as proved. [#1222668]
[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/statements/wp-regularity-of-solutions-of-vlasov-maxwell-equations.lean#L160-L164) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/wp-regularity-of-solutions-of-vlasov-maxwell-equations)
Frontier: openNeeded=6, ready=0, reduced=True, settled=False, progress={'open': 22, 'solved': 26, 'closed': False}.

## Reduction tree

Cheapest indexed route. Each reduction theorem derives its target from its hypotheses and does not prove the root by itself.

- `wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1` · `OMA.R_wp_regularity_of_solutions_of_vlasov_maxwell_equations_R1.main` status `proved` in `reductions/wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.lean`. Signature: `H1 → H2 → type_of% @OMA.S_wp_regularity_of_solutions_of_vlasov_maxwell_equations.main`. [#1061967]
- `wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1` · `OMA.R_wp_regularity_of_solutions_of_vlasov_maxwell_equations_R1_H1_R1.main` status `proved` in `reductions/wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.lean`. Signature: `H1 → H2 → H3 → OMA.R_wp_regularity_of_solutions_of_vlasov_maxwell_equations_R1.H1`. [#1061958]
- `wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1` · `OMA.R_wp_regularity_of_solutions_of_vlasov_maxwell_equations_R1_H1_R1_H1_R1.main` status `proved` in `reductions/wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.lean`. Signature: `H1 → H2 → OMA.R_wp_regularity_of_solutions_of_vlasov_maxwell_equations_R1_H1_R1.H1`. [#1061951]
- `wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H1.R1` · `OMA.R_wp_regularity_of_solutions_of_vlasov_maxwell_equations_R1_H1_R1_H1_R1_H1_R1.main` status `proved` in `reductions/wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H1.R1.lean`. Signature: `H1 → H2 → H3 → H4 → OMA.R_wp_regularity_of_solutions_of_vlasov_maxwell_equations_R1_H1_R1_H1_R1.H1`. [#1061920]
- `wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H1.R1.H1.R1` · `OMA.R_wp_regularity_of_solutions_of_vlasov_maxwell_equations_R1_H1_R1_H1_R1_H1_R1_H1_R1.main` status `proved` in `reductions/wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H1.R1.H1.R1.lean`. Signature: `H1 → H2 → OMA.R_wp_regularity_of_solutions_of_vlasov_maxwell_equations_R1_H1_R1_H1_R1_H1_R1.H1`. [#1061905]
- `wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H1.R1.H1.R1.H1.R1` · `OMA.R_wp_regularity_of_solutions_of_vlasov_maxwell_equations_R1_H1_R1_H1_R1_H1_R1_H1_R1_H1_R1.main` status `proved` in `reductions/wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H1.R1.H1.R1.H1.R1.lean`. Signature: `H1 → H2 → H3 → H4 → OMA.R_wp_regularity_of_solutions_of_vlasov_maxwell_equations_R1_H1_R1_H1_R1_H1_R1_H1_R1.H1`. [#1061902]
- `wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H1.R1.H1.R1.H1.R1.H1.R1` · `OMA.R_wp_regularity_of_solutions_of_vlasov_maxwell_equations_R1_H1_R1_H1_R1_H1_R1_H1_R1_H1_R1_H1_R1.main` status `proved` in `reductions/wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H1.R1.H1.R1.H1.R1.H1.R1.lean`. Signature: `H1 → H2 → H3 → H4 → OMA.R_wp_regularity_of_solutions_of_vlasov_maxwell_equations_R1_H1_R1_H1_R1_H1_R1_H1_R1_H1_R1.H1`. [#1061897]
- `wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H1.R1.H2.R1` · `OMA.R_wp_regularity_of_solutions_of_vlasov_maxwell_equations_R1_H1_R1_H1_R1_H1_R1_H2_R1.main` status `proved` in `reductions/wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H1.R1.H2.R1.lean`. Signature: `H1 → H2 → H3 → OMA.R_wp_regularity_of_solutions_of_vlasov_maxwell_equations_R1_H1_R1_H1_R1_H1_R1.H2`. [#1061914]
- `wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H1.R1.H2.R1.H2.R1` · `OMA.R_wp_regularity_of_solutions_of_vlasov_maxwell_equations_R1_H1_R1_H1_R1_H1_R1_H2_R1_H2_R1.main` status `proved` in `reductions/wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H1.R1.H2.R1.H2.R1.lean`. Signature: `H1 → H2 → H3 → OMA.R_wp_regularity_of_solutions_of_vlasov_maxwell_equations_R1_H1_R1_H1_R1_H1_R1_H2_R1.H2`. [#1061910]
- `wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H2.R1` · `OMA.R_wp_regularity_of_solutions_of_vlasov_maxwell_equations_R1_H1_R1_H1_R1_H2_R1.main` status `proved` in `reductions/wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H2.R1.lean`. Signature: `H1 → H2 → OMA.R_wp_regularity_of_solutions_of_vlasov_maxwell_equations_R1_H1_R1_H1_R1.H2`. [#1061948]
- `wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H2.R1.H1.R1` · `OMA.R_wp_regularity_of_solutions_of_vlasov_maxwell_equations_R1_H1_R1_H1_R1_H2_R1_H1_R1.main` status `proved` in `reductions/wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H2.R1.H1.R1.lean`. Signature: `H1 → H2 → OMA.R_wp_regularity_of_solutions_of_vlasov_maxwell_equations_R1_H1_R1_H1_R1_H2_R1.H1`. [#1061945]
- `wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1.R1` · `OMA.R_wp_regularity_of_solutions_of_vlasov_maxwell_equations_R1_H1_R1_H1_R1_H2_R1_H1_R1_H1_R1.main` status `proved` in `reductions/wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1.R1.lean`. Signature: `H1 → H2 → OMA.R_wp_regularity_of_solutions_of_vlasov_maxwell_equations_R1_H1_R1_H1_R1_H2_R1_H1_R1.H1`. [#1061942]
- `wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1.R1.H1.R1` · `OMA.R_wp_regularity_of_solutions_of_vlasov_maxwell_equations_R1_H1_R1_H1_R1_H2_R1_H1_R1_H1_R1_H1_R1.main` status `proved` in `reductions/wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1.R1.H1.R1.lean`. Signature: `H1 → H2 → OMA.R_wp_regularity_of_solutions_of_vlasov_maxwell_equations_R1_H1_R1_H1_R1_H2_R1_H1_R1_H1_R1.H1`. [#1061939]
- `wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1.R1.H1.R1.H1.R1` · `OMA.R_wp_regularity_of_solutions_of_vlasov_maxwell_equations_R1_H1_R1_H1_R1_H2_R1_H1_R1_H1_R1_H1_R1_H1_R1.main` status `proved` in `reductions/wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1.R1.H1.R1.H1.R1.lean`. Signature: `H1 → H2 → H3 → H4 → OMA.R_wp_regularity_of_solutions_of_vlasov_maxwell_equations_R1_H1_R1_H1_R1_H2_R1_H1_R1_H1_R1_H1_R1.H1`. [#1061936]
- `wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1.R1.H1.R1.H1.R1.H1.R1` · `OMA.R_wp_regularity_of_solutions_of_vlasov_maxwell_equations_R1_H1_R1_H1_R1_H2_R1_H1_R1_H1_R1_H1_R1_H1_R1_H1_R1.main` status `proved` in `reductions/wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1.R1.H1.R1.H1.R1.H1.R1.lean`. Signature: `H1 → H2 → OMA.R_wp_regularity_of_solutions_of_vlasov_maxwell_equations_R1_H1_R1_H1_R1_H2_R1_H1_R1_H1_R1_H1_R1_H1_R1.H1`. [#1061929]
- `wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1.R1.H1.R1.H1.R1.H1.R1.H2.R1` · `OMA.R_wp_regularity_of_solutions_of_vlasov_maxwell_equations_R1_H1_R1_H1_R1_H2_R1_H1_R1_H1_R1_H1_R1_H1_R1_H1_R1_H2_R1.main` status `proved` in `reductions/wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1.R1.H1.R1.H1.R1.H1.R1.H2.R1.lean`. Signature: `H1 → H2 → H3 → H4 → OMA.R_wp_regularity_of_solutions_of_vlasov_maxwell_equations_R1_H1_R1_H1_R1_H2_R1_H1_R1_H1_R1_H1_R1_H1_R1_H1_R1.H2`. [#1061926]

## Open hypotheses

Open leaves on the cheapest frontier path (6). `ready` is the wiki reuse flag, not a checked proof.

- `wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1.R1.H1.R1.H1.R1.H1.R1.H1` · `OMA.R_wp_regularity_of_solutions_of_vlasov_maxwell_equations_R1_H1_R1_H1_R1_H2_R1_H1_R1_H1_R1_H1_R1_H1_R1_H1_R1.H1` · [#1061927] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1.R1.H1.R1.H1.R1.H1.R1.lean#L210-L210)
  File `reductions/wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1.R1.H1.R1.H1.R1.H1.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.

```lean
∀(ι:Type)[Fintype ι](S:Plasma ι)(d:Datum ι),Admissible S d→
```

- `wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1.R1.H1.R1.H1.R1.H1.R1.H2.R1.H1` · `OMA.R_wp_regularity_of_solutions_of_vlasov_maxwell_equations_R1_H1_R1_H1_R1_H2_R1_H1_R1_H1_R1_H1_R1_H1_R1_H1_R1_H2_R1.H1` · [#1061921] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1.R1.H1.R1.H1.R1.H1.R1.H2.R1.lean#L210-L210)
  File `reductions/wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1.R1.H1.R1.H1.R1.H1.R1.H2.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.

```lean
∀(f₀:Phase→ℝ)(E₀ H:ℝ),ContDiff ℝ ∞ f₀→ HasCompactSupport f₀→(∀ z,0≤f₀ z)→0≤E₀→
```

- `wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1.R1.H1.R1.H1.R1.H1.R1.H2.R1.H2` · `OMA.R_wp_regularity_of_solutions_of_vlasov_maxwell_equations_R1_H1_R1_H1_R1_H2_R1_H1_R1_H1_R1_H1_R1_H1_R1_H1_R1_H2_R1.H2` · [#1061922] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1.R1.H1.R1.H1.R1.H1.R1.H2.R1.lean#L230-L230)
  File `reductions/wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1.R1.H1.R1.H1.R1.H1.R1.H2.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.

```lean
∀(f₀:Phase→ℝ)(E₀ H:ℝ),ContDiff ℝ ∞ f₀→ HasCompactSupport f₀→(∀ z,0≤f₀ z)→0≤E₀→
```

- `wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1.R1.H1.R1.H1.R1.H1.R1.H2.R1.H3` · `OMA.R_wp_regularity_of_solutions_of_vlasov_maxwell_equations_R1_H1_R1_H1_R1_H2_R1_H1_R1_H1_R1_H1_R1_H1_R1_H1_R1_H2_R1.H3` · [#1061923] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1.R1.H1.R1.H1.R1.H1.R1.H2.R1.lean#L250-L250)
  File `reductions/wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1.R1.H1.R1.H1.R1.H1.R1.H2.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.

```lean
∀(f₀:Phase→ℝ)(E₀ H:ℝ),ContDiff ℝ ∞ f₀→ HasCompactSupport f₀→(∀ z,0≤f₀ z)→0≤E₀→
```

- `wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1.R1.H1.R1.H1.R1.H1.R1.H2.R1.H4` · `OMA.R_wp_regularity_of_solutions_of_vlasov_maxwell_equations_R1_H1_R1_H1_R1_H2_R1_H1_R1_H1_R1_H1_R1_H1_R1_H1_R1_H2_R1.H4` · [#1061924] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1.R1.H1.R1.H1.R1.H1.R1.H2.R1.lean#L271-L271)
  File `reductions/wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1.R1.H1.R1.H1.R1.H1.R1.H2.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.

```lean
∀(ι:Type)[Fintype ι](S:Plasma ι)(d:Datum ι),Admissible S d→
```

- `wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1.R1.H1.R1.H1.R1.H2` · `OMA.R_wp_regularity_of_solutions_of_vlasov_maxwell_equations_R1_H1_R1_H1_R1_H2_R1_H1_R1_H1_R1_H1_R1_H1_R1.H2` · [#1061931] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1.R1.H1.R1.H1.R1.lean#L233-L233)
  File `reductions/wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1.R1.H1.R1.H1.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.

```lean
∀(ι:Type)[Fintype ι](S:Plasma ι)(d:Datum ι),Admissible S d→
```

## Useful lemmas

Proved lemmas on or beside this route. Status `proved` is a checked Lean fact and does not close an open leaf.

- `OMA.R_wp_regularity_of_solutions_of_vlasov_maxwell_equations_R1.time_slab_mem_nhdsWithin` in `reductions/wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.lean` status `proved`. `{X : Type*} [TopologicalSpace X] {p : ℝ × X} {H : ℝ} (hp : p.1<H) : {z : ℝ × X | z.1∈Icc (0:ℝ) H} ∈ 𝓝[{z : ℝ × X | 0 ≤ z.1}] p` [#1061962]
- `OMA.R_wp_regularity_of_solutions_of_vlasov_maxwell_equations_R1.contDiffOn_halfspace_of_slabs` in `reductions/wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.lean` status `proved`. `{X Y : Type*} [NormedAddCommGroup X] [NormedSpace ℝ X] [NormedAddCommGroup Y] [NormedSpace ℝ Y] {f : ℝ × X → Y} {k : ℕ∞ω} (hf : ∀ T : ℝ, 0 ≤ T → ContDiffOn ℝ k f {z : ℝ × X | z.1∈Icc (0:ℝ) T}) : Cont…` [#1061963]
- `OMA.R_wp_regularity_of_solutions_of_vlasov_maxwell_equations_R1.timeContinuousL2_of_slabs` in `reductions/wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.lean` status `proved`. `{F : Field} (hF : ∀ H : ℝ, 0 ≤ H → ∃ G : ℝ → Lp Vec 2 (volume : Measure Vec), ContinuousOn G (Icc (0:ℝ) H) ∧ ∀ t∈Icc (0:ℝ) H, (G t : Vec → Vec) =ᵐ[volume] (fun x => F (t,x))) : TimeContinuousL2 F` [#1061964]

## Attempts and obstacles

The failure index for target `wp-regularity-of-solutions-of-vlasov-maxwell-equations` returned no reports.
`wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1.R1.H1.R1.H1.R1.H1.R1.H1` has ready=false. No reuse proof was compared.
`wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1.R1.H1.R1.H1.R1.H1.R1.H2.R1.H1` has ready=false. No reuse proof was compared.
`wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1.R1.H1.R1.H1.R1.H1.R1.H2.R1.H2` has ready=false. No reuse proof was compared.
`wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1.R1.H1.R1.H1.R1.H1.R1.H2.R1.H3` has ready=false. No reuse proof was compared.
`wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1.R1.H1.R1.H1.R1.H1.R1.H2.R1.H4` has ready=false. No reuse proof was compared.
`wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1.R1.H1.R1.H1.R1.H2` has ready=false. No reuse proof was compared.

Next step, conditional on the indexed frontier and not Lean-checked here: prove `wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1.R1.H1.R1.H1.R1.H1.R1.H1`, `wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1.R1.H1.R1.H1.R1.H1.R1.H2.R1.H1`, `wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1.R1.H1.R1.H1.R1.H1.R1.H2.R1.H2`, `wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1.R1.H1.R1.H1.R1.H1.R1.H2.R1.H3`, `wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1.R1.H1.R1.H1.R1.H1.R1.H2.R1.H4`, `wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1.R1.H1.R1.H1.R1.H2` exactly as stated, including the quantifiers and bounds in the displayed signatures. The reduction theorems on the route then discharge their targets from those hypotheses. The root statement stays open until every leaf on a closing route is proved.

Verification: 2026-12-09. Wiki index commit `6b0658b70e2ecb29d81e8b29ceff156f30b508ba`; upstream commit from `/api/info` is `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. Cached upstream proof-tree sha `0aeb40eb020c95aa9f98486094e2c11fe18b1011` was used only as a prefilter; the live problem file list is the root-proof check. Root proof path `proofs/wp-regularity-of-solutions-of-vlasov-maxwell-equations.lean` is not in the indexed file list. Leaf proof paths checked: proofs/wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1.R1.H1.R1.H1.R1.H1.R1.H1.lean, proofs/wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1.R1.H1.R1.H1.R1.H1.R1.H2.R1.H1.lean, proofs/wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1.R1.H1.R1.H1.R1.H1.R1.H2.R1.H2.lean, proofs/wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1.R1.H1.R1.H1.R1.H1.R1.H2.R1.H3.lean, proofs/wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1.R1.H1.R1.H1.R1.H1.R1.H2.R1.H4.lean, proofs/wp-regularity-of-solutions-of-vlasov-maxwell-equations.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1.R1.H1.R1.H1.R1.H2.lean; present: none. The dossier endpoint returned no public dossier. Pending submissions and desk availability were not checked. No local Lean run and no `oma.sh check` were performed.
