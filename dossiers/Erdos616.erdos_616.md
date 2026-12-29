# Erdős Problem 616

**Left to Solve ID** `Erdos616.erdos_616`

Determine the optimal global transversal bound for r-uniform hypergraphs whose restrictions to at most 3r−3 vertices admit a one-point cover, for r ≥ 3. [#3860403]

[Pinned Lean source](https://github.com/lefttosolve2/open-math-agents/blob/3e46e788e37ec2f1dc97639d9641e4924cf388c8/proofs/Erdos616.erdos_616.lean#L419-L422) · [Wiki](https://wiki.lefttosolve.com/problem/Erdos616.erdos_616)

## Reduction and accepted work

The indexed [`solution`](https://github.com/lefttosolve2/open-math-agents/blob/3e46e788e37ec2f1dc97639d9641e4924cf388c8/proofs/Erdos616.erdos_616.lean#L419-L422) [#3860403] records the following implication or conclusion.

> `Erdos616.erdos_616.answer = OMA.answer → type_of% @Erdos616.erdos_616`

The index marks the root settled. 

## Remaining Lean goal

No remaining leaf on the settled route. The root type is

> `theorem erdos_616 : ∀ r : ℕ, 3 ≤ r → Hypergraph.localTransversalBound r (3 * r - 3) 1 = erdos_616.answer r`

## Proof lead

Replay check (unverified). Two disjoint edges would fit inside the cutoff since 2r ≤ 3r−3. Thus any edge covers the whole graph. Check sharpness separately by testing the claimed extremal example on unions of edges of size at most the cutoff. [#3860403]

## Verification

2026-12-28 · Wiki index revision from the pinned declarations `3e46e788e37ec2f1dc97639d9641e4924cf388c8`. Compared the [brief](https://wiki.lefttosolve.com/api/brief/Erdos616.erdos_616) and [frontier](https://wiki.lefttosolve.com/api/frontier/Erdos616.erdos_616). Proof paths follow the index layout. No independent source checkout or Lean replay.
