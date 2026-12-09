# Strongly invertible Legendrian knots

**Left to Solve ID** `arxiv-2311.07974`

## Summary

Conjectures 7.1 and 7.2, https://arxiv.org/html/2311.07974#S7. Use the standard contact form dz - y dx and the half-turn about the x-axis from Section 1. The usual and equivariant Thurston–Bennequin maxima range over all representatives of the smooth knot type, as in Definition 1.6. The named smooth knot types use the handed planar diagram codes in https://katlas.org/wiki/9_42 and Bar-Natan's table https://katlas.math.toronto.edu/drorbn/AcademicPensieve/2019-09/Dalyell/nb/AllKnots.pdf for 9_42 and 10_125. The smooth mirror in Conjecture 7.2 reflects one coordinate. The reversed Legendrian mirror reverses the parametrization after the half-turn.

Root statement:

```lean
(∃ equivariant usual : ℤ, IsGreatest equivariantTB942 equivariant ∧ IsGreatest ordinaryTB942 usual ∧ equivariant < usual) ∧ (∀ K : Curve, IsLegendrian K → IsMirror10125 K → HasTB K (-6) → LegendrianIsotopic K (reverseMirror K) ∧ ¬ ∃ J : Curve, IsStronglyInvertible J ∧ LegendrianIsotopic K J)
```

The root declaration is status `open` and is not treated as proved. [#1238500]
[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/statements/arxiv-2311.07974.lean#L139-L145) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2311.07974)
Frontier: openNeeded=1, ready=0, reduced=False, settled=False, progress={'open': 1, 'solved': 0, 'closed': False}.

## Reduction tree

The frontier response lists no intermediate `via` nodes. The open leaves below are the recorded route.

## Open hypotheses

Open leaves on the cheapest frontier path (1). `ready` is the wiki reuse flag, not a checked proof.

- `arxiv-2311.07974` · `OMA.S_arxiv_2311_07974.main` · [#1238500] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/statements/arxiv-2311.07974.lean#L139-L145)
  File `statements/arxiv-2311.07974.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.

```lean
(∃ equivariant usual : ℤ, IsGreatest equivariantTB942 equivariant ∧ IsGreatest ordinaryTB942 usual ∧ equivariant < usual) ∧ (∀ K : Curve, IsLegendrian K → IsMirror10125 K → HasTB K (-6) → LegendrianIsotopic K (reverseMirror K) ∧ ¬ ∃ J : Curve, IsStronglyInvertible J ∧ LegendrianIsotopic K J)
```

## Useful lemmas

The fetched declaration pages contain no proved lemma outside the statement file.

## Attempts and obstacles

The failure index for target `arxiv-2311.07974` returned no reports.
`arxiv-2311.07974` has ready=false. No reuse proof was compared.

Next step, conditional on the indexed frontier and not Lean-checked here: prove the open leaves exactly as stated. The reduction theorems on the route then discharge their targets from those hypotheses. The root statement stays open until every leaf on a closing route is proved.

Verification: 2026-12-09. Wiki index commit `6b0658b70e2ecb29d81e8b29ceff156f30b508ba`; upstream commit from `/api/info` is `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. Root proof path `proofs/arxiv-2311.07974.lean` is not in the indexed file list. Leaf proof paths checked: proofs/arxiv-2311.07974.lean; present: none. The dossier endpoint returned no public dossier. Pending submissions and desk availability were not checked.
