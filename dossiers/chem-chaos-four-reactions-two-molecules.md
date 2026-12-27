# Can four reactions with at most two molecules on each side be chaotic?

**Left to Solve ID** `chem-chaos-four-reactions-two-molecules`

Two cases remain for the entropy obstruction in three dimensions. See the [wiki](https://wiki.lefttosolve.com/problem/chem-chaos-four-reactions-two-molecules) and the pinned statement [`OMA.S_chem_chaos_four_reactions_two_molecules.main`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/statements/chem-chaos-four-reactions-two-molecules.lean#L57-L61) [#3373752].

## Reduction and accepted work

[`OMA.R_chem_chaos_four_reactions_two_molecules_R1.main`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/chem-chaos-four-reactions-two-molecules.R1.lean#L315-L320) [#3728546] combines `H1 → H2 → H3 → type_of% @OMA.S_chem_chaos_four_reactions_two_molecules.main`.
- [`OMA.R_chem_chaos_four_reactions_two_molecules_R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/chem-chaos-four-reactions-two-molecules.R1.lean#L295-L301) [#3728544] has an indexed [proof](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/proofs/chem-chaos-four-reactions-two-molecules.R1.H2.lean). Regime 2 (nonnegative linear Lyapunov function): a linear functional `w ⬝ v` is nondecreasing along every trajectory in the nonnegative orthant, strictly increasing whenever at least one positively weighted reaction has nonzero rate.

## Remaining Lean goal

`chem-chaos-four-reactions-two-molecules.R1.H1` · [`OMA.R_chem_chaos_four_reactions_two_molecules_R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/chem-chaos-four-reactions-two-molecules.R1.lean#L286-L290) [#3728543]

```lean
∀ N : List Reaction, N.length ≤ 4 → (∀ r ∈ N, 0 < r.k ∧ ∑ j, r.reac j ≤ 2 ∧ ∑ j, r.prod j ≤ 2) → (∃ w : Fin 3 → ℝ, w ≠ 0 ∧ ∀ r ∈ N, ∑ i : Fin 3, w i * ((r.prod i : ℝ) - r.reac i) = 0) → ¬ Chaotic (field N)
```

`chem-chaos-four-reactions-two-molecules.R1.H3` · [`OMA.R_chem_chaos_four_reactions_two_molecules_R1.H3`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/chem-chaos-four-reactions-two-molecules.R1.lean#L305-L313) [#3728545]

```lean
∀ N : List Reaction, N.length = 4 → (∀ r ∈ N, 0 < r.k ∧ ∑ j, r.reac j ≤ 2 ∧ ∑ j, r.prod j ≤ 2) → (∀ w : Fin 3 → ℝ, (∀ k : Fin N.length, ∑ i : Fin 3, w i * (((N.get k).prod i : ℝ) - (N.get k).reac i) = 0) → w = 0) → (∃ c : Fin N.length → ℝ, (∀ k, 0 < c k) ∧ ∀ i : Fin 3, ∑ k : Fin N.length, c k * (((N.get k).prod i : ℝ) - (N.get k).reac i) = 0) → ¬ Chaotic (field N)
```

## Proof lead

Proposed step (unverified) — In H1 differentiate the conserved linear functional and restrict the flow to its affine planes. In H3 use rank three to show the positive dependence spans the kernel. A separate entropy bound is needed in each case.

## Verification

2026-12-26 · Wiki index `8f28ef159670fc0b6fca72fc12a84ca132752313`. Checked the brief and frontier against pinned declaration records. No full proof replay or Lean compilation.
