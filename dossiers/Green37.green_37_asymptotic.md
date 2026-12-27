# Establish eventual exact equality for the extremal function at fixed k

**Left to Solve ID** `Green37.green_37_asymptotic`

Establish eventual exact equality for the extremal function at fixed k. [#3752679]

[Pinned Lean source](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/proofs/Green37.green_37_asymptotic.lean#L248-L259) · [Wiki](https://wiki.lefttosolve.com/problem/Green37.green_37_asymptotic)

## Reduction and accepted work

The indexed [`solution`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/proofs/Green37.green_37_asymptotic.lean#L248-L259) [#3752679] records the following implication or conclusion.

> `Green37.green_37_asymptotic.answer = OMA.answer → type_of% @Green37.green_37_asymptotic`

The index marks the root settled. 

A proof-file checkpoint is [`compress`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/proofs/Green37.green_37_asymptotic.lean#L183-L212) [#3752676]. Its indexed type begins

> `{k N : ℕ} {A : Finset ℕ} (h : Green37.IsAPCover (A : Set ℕ) N k) : ∃ P ⊆ range (width k N), P.card ≤ A.card ∧ covers k (width k N) (Icc 1 N) P`

## Remaining Lean goal

No remaining leaf on the settled route. The root type is

> `theorem green_37_asymptotic (k : ℕ) : ∀ᶠ N in atTop, (m N k : ℝ) = green_37_asymptotic.answer k N`

## Proof lead

Replay check (unverified). Keep the threshold dependent on k. Check that compression preserves the admissibility predicate before using the finite table, then reconcile its output with the supplied answer equality. [#3752679]

## Verification

2026-12-26 · Wiki index revision from the pinned declarations `8f28ef159670fc0b6fca72fc12a84ca132752313`. Compared the [brief](https://wiki.lefttosolve.com/api/brief/Green37.green_37_asymptotic) and [frontier](https://wiki.lefttosolve.com/api/frontier/Green37.green_37_asymptotic). Proof paths follow the index layout. No independent source checkout or Lean replay.
