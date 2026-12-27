# Determine the limiting density of a largest triple-free set

**Left to Solve ID** `Erdos302.erdos_302.parts.i`

Determine the limiting density of a largest triple-free set. [#3009948]

[Pinned Lean source](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/proofs/Erdos302.erdos_302.parts.i.lean#L4395-L4399) · [Wiki](https://wiki.lefttosolve.com/problem/Erdos302.erdos_302.parts.i)

## Reduction and accepted work

The indexed [`solution`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/proofs/Erdos302.erdos_302.parts.i.lean#L4395-L4399) [#3009948] records the following implication or conclusion.

> `Erdos302.erdos_302.parts.i.answer = OMA.answer → type_of% @Erdos302.erdos_302.parts.i`

The index marks the root settled. 

A proof-file checkpoint is [`mertens_one_upper`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/proofs/Erdos302.erdos_302.parts.i.lean#L809-L848) [#3009874]. Its indexed type begins

> `(n : ℕ) (hn : 1 ≤ n) : ∑ p ∈ Nat.primesLE n, Real.log p / p ≤ Real.log n + Real.log 4`

## Remaining Lean goal

No remaining leaf on the settled route. The root type is

> `theorem erdos_302.parts.i (f : ℕ → ℕ) (hf : ∀ N, IsMaxNoTripleCard N (f N)) : Tendsto (fun N : ℕ => (f N : ℝ) / N) atTop (𝓝 erdos_302.parts.i.answer)`

## Proof lead

Replay check (unverified). Use maximal cardinality to sandwich f between an explicit admissible family and an upper counting estimate. Divide only on the eventual positive tail and compare both errors after normalization. [#3009948]

## Verification

2026-12-26 · Wiki index revision from the pinned declarations `8f28ef159670fc0b6fca72fc12a84ca132752313`. Compared the [brief](https://wiki.lefttosolve.com/api/brief/Erdos302.erdos_302.parts.i) and [frontier](https://wiki.lefttosolve.com/api/frontier/Erdos302.erdos_302.parts.i). Proof paths follow the index layout. No independent source checkout or Lean replay.
