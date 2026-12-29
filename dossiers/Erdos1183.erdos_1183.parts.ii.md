# Erdős Problem 1183 — ii

**Left to Solve ID** `Erdos1183.erdos_1183.parts.ii`

Estimate the largest guaranteed monochromatic union-closed family in a two-colouring of the Boolean lattice, up to constant factors. [#3815133]

[Pinned Lean source](https://github.com/lefttosolve2/open-math-agents/blob/3e46e788e37ec2f1dc97639d9641e4924cf388c8/proofs/Erdos1183.erdos_1183.parts.ii.lean#L458-L464) · [Wiki](https://wiki.lefttosolve.com/problem/Erdos1183.erdos_1183.parts.ii)

## Reduction and accepted work

The indexed [`solution`](https://github.com/lefttosolve2/open-math-agents/blob/3e46e788e37ec2f1dc97639d9641e4924cf388c8/proofs/Erdos1183.erdos_1183.parts.ii.lean#L458-L464) [#3815133] records the following implication or conclusion.

> `Erdos1183.erdos_1183.parts.ii.answer = OMA.answer → type_of% @Erdos1183.erdos_1183.parts.ii`

The index marks the root settled. 

## Remaining Lean goal

No remaining leaf on the settled route. The root type is

> `theorem erdos_1183.parts.ii : (fun n : ℕ ↦ (F n : ℝ)) =Θ[atTop] erdos_1183.parts.ii.answer`

## Proof lead

Replay check (unverified). For the lower inequality extract a family for each colouring before minimizing over colourings. For the upper inequality exhibit one colouring controlling every union-closed family. Transport both eventual bounds along the answer equality without imposing intersection closure. [#3815133]

## Verification

2026-12-28 · Wiki index revision from the pinned declarations `3e46e788e37ec2f1dc97639d9641e4924cf388c8`. Compared the [brief](https://wiki.lefttosolve.com/api/brief/Erdos1183.erdos_1183.parts.ii) and [frontier](https://wiki.lefttosolve.com/api/frontier/Erdos1183.erdos_1183.parts.ii). Proof paths follow the index layout. No independent source checkout or Lean replay.
