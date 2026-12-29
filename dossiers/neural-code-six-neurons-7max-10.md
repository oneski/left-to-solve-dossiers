# Is this six-neuron code convex? Code A.3 (10) of the wheels paper

**Left to Solve ID** `neural-code-six-neurons-7max-10`

Verify the open convex realization of code A.3 (10) in zero-based indexing. [Wiki](https://wiki.lefttosolve.com/problem/neural-code-six-neurons-7max-10) · [Lean root record](https://github.com/lefttosolve2/open-math-agents/blob/8ad46a3beab31dd65a6bb4f24442e97f2b657bf8/statements/neural-code-six-neurons-7max-10.lean#L34-L35) [#3956508]

## Reduction and accepted work

The direct proof [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/8ad46a3beab31dd65a6bb4f24442e97f2b657bf8/proofs/neural-code-six-neurons-7max-10.lean#L545-L548) [#3950166] has indexed type `type_of% @OMA.S_neural_code_six_neurons_7max_10.main`.

## Remaining Lean goal

No open leaves remain in the indexed frontier. Indexed statement or extract [#3956508] 

```lean
IsConvexCode code
```

## Proof lead

Independent verification idea (unverified) — Audit the positive direction by associating a point to each listed word, including the exterior empty atom. For the converse enumerate the 64 candidate masks and for each forbidden mask derive infeasibility of simultaneous membership and nonmembership, retaining weak inequalities on excluded open facets.

## Verification

2026-12-28 · Wiki index `8ad46a3beab31dd65a6bb4f24442e97f2b657bf8`. Checked the brief and frontier against pinned declaration records only. No source replay or Lean compilation.
