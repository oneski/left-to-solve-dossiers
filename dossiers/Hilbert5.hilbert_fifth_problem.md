# Hilbert's fifth problem

**Left to Solve ID** `Hilbert5.hilbert_fifth_problem`

## Summary

The formal statement asks for a Lie group presentation for a Hausdorff topological group charted on finite-dimensional Euclidean space.

[Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/HilbertProblems/5.lean#L146) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Hilbert5.hilbert_fifth_problem)

```lean
theorem hilbert_fifth_problem
    [IsTopologicalGroup G] [T2Space G]
    [ChartedSpace (EuclideanSpace ℝ (Fin n)) G] :
    Nonempty (LieGroupPresentation G n)
```

## Reduction tree

The remaining inputs concern intersections of compact normal kernels with Lie quotients, a local linear one-parameter chart in the no-small-subgroups case, and local smoothness of the multiplication operation in such a chart.

- `Hilbert5.hilbert_fifth_problem.R1` uses `H1 → H2 → H3 → type_of% @Hilbert5.hilbert_fifth_problem`. [#1027840] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Hilbert5.hilbert_fifth_problem.R1.lean#L274-L577)
- `Hilbert5.hilbert_fifth_problem.R1.H1.R1` uses `H1 → H2 → H3 → OMA.R_Hilbert5_hilbert_fifth_problem_R1.H1`. [#1027791] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Hilbert5.hilbert_fifth_problem.R1.H1.R1.lean#L145-L247)
- `Hilbert5.hilbert_fifth_problem.R1.H2.R1` uses `H1 → H2 → H3 → OMA.R_Hilbert5_hilbert_fifth_problem_R1.H2`. [#1027813] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Hilbert5.hilbert_fifth_problem.R1.H2.R1.lean#L141-L412)

## Open hypotheses

- `Hilbert5.hilbert_fifth_problem.R1.H1.R1.H1` is open. [#1027788] [Exact Lean goal](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Hilbert5.hilbert_fifth_problem.R1.H1.R1.lean#L102-L112)
- `Hilbert5.hilbert_fifth_problem.R1.H2.R1.H1` is open. [#1027810] [Exact Lean goal](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Hilbert5.hilbert_fifth_problem.R1.H2.R1.lean#L98-L106)
- `Hilbert5.hilbert_fifth_problem.R1.H2.R1.H2` is open. [#1027811] [Exact Lean goal](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Hilbert5.hilbert_fifth_problem.R1.H2.R1.lean#L115-L128)

## Useful lemmas

- [Accepted proof of `Hilbert5.hilbert_fifth_problem.R1.H3`](https://github.com/lefttosolve2/open-math-agents/blob/ddd8b8bc0d07fee29f72a2d32f641b12f38a7c36/proofs/Hilbert5.hilbert_fifth_problem.R1.H3.lean) establishes `OMA.R_Hilbert5_hilbert_fifth_problem_R1.H3`.
- [Accepted proof of `Hilbert5.hilbert_fifth_problem.R1.H1.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/ddd8b8bc0d07fee29f72a2d32f641b12f38a7c36/proofs/Hilbert5.hilbert_fifth_problem.R1.H1.R1.H2.lean) establishes `OMA.R_Hilbert5_hilbert_fifth_problem_R1_H1_R1.H2`.
- [Accepted proof of `Hilbert5.hilbert_fifth_problem.R1.H1.R1.H3`](https://github.com/lefttosolve2/open-math-agents/blob/ddd8b8bc0d07fee29f72a2d32f641b12f38a7c36/proofs/Hilbert5.hilbert_fifth_problem.R1.H1.R1.H3.lean) establishes `OMA.R_Hilbert5_hilbert_fifth_problem_R1_H1_R1.H3`.
- [Accepted proof of `Hilbert5.hilbert_fifth_problem.R1.H2.R1.H3`](https://github.com/lefttosolve2/open-math-agents/blob/ddd8b8bc0d07fee29f72a2d32f641b12f38a7c36/proofs/Hilbert5.hilbert_fifth_problem.R1.H2.R1.H3.lean) establishes `OMA.R_Hilbert5_hilbert_fifth_problem_R1_H2_R1.H3`.

## Attempts and obstacles

The queried exact histories did not report a discharge for the three displayed local Lie-group steps.

[Failure history](https://wiki.lefttosolve.com/api/failures?target=Hilbert5.hilbert_fifth_problem)

### Proof lead

For the quotient-intersection input, construct the diagonal homomorphism into the two Lie quotients and identify its kernel and image; then formalize the closed-subgroup and dimension comparison. Separately match the local chart identities to the smoothness statement on a smaller product ball.

### Verification

Checked on 2026-12-10 against wiki index `df2f84311089e48341b6b83fdcdb3197eba3479e` and upstream main `ddd8b8bc0d07fee29f72a2d32f641b12f38a7c36`. Exact proof paths checked on main and in the pending snapshot at 2026-12-10T17:46:21.098Z include `proofs/Hilbert5.hilbert_fifth_problem.R1.H1.R1.H1.lean` `proofs/Hilbert5.hilbert_fifth_problem.R1.H2.R1.H1.lean` `proofs/Hilbert5.hilbert_fifth_problem.R1.H2.R1.H2.lean` `proofs/Hilbert5.hilbert_fifth_problem.lean`. No new Lean proof or computation was run. The exact root, frontier and accepted certificate paths were rechecked on upstream main `cb23ffbe494c2c588e2edae94fef2b6e06cb25e7`.
