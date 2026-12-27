# Characterize injective comodules as retracts of sums of copies of the coalgebra

**Left to Solve ID** `arxiv-2212.12198`

Characterize injective comodules as retracts of sums of copies of the coalgebra. [#3167544]

[Pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/statements/arxiv-2212.12198.lean#L152-L159) · [Wiki](https://wiki.lefttosolve.com/problem/arxiv-2212.12198)

## Reduction and accepted work

The indexed [`solution`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/proofs/arxiv-2212.12198.lean#L54-L70) [#3475100] records the following implication or conclusion.

> `type_of% @OMA.S_arxiv_2212_12198.main`

The index marks the root settled. The statement [`main`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/statements/arxiv-2212.12198.lean#L152-L159) [#3167544] has status solved. 

## Remaining Lean goal

No remaining leaf on the settled route. The root type is

> `∀ (k C V : Type) [Field k] [AddCommGroup C] [Module k C] [Coalgebra k C] [AddCommGroup V] [Module k V] (hV : RightComodule k C V), IsInjective hV ↔ ∃ (ι : Type) (s : ComoduleHom hV (directSumComodule k C ι)) (r : ComoduleHom (directSumComodule k C ι) hV), r.comp s = ComoduleHom.id hV`

## Proof lead

Replay check (unverified). Use the coaction to embed into a cofree comodule and the counit to show injectivity of that map. Split it by injectivity of the object, then verify extension along monomorphisms passes to retracts. [#3167544]

## Verification

2026-12-26 · Wiki index revision from the pinned declarations `8f28ef159670fc0b6fca72fc12a84ca132752313`. Compared the [brief](https://wiki.lefttosolve.com/api/brief/arxiv-2212.12198) and [frontier](https://wiki.lefttosolve.com/api/frontier/arxiv-2212.12198). Proof paths follow the index layout. No independent source checkout or Lean replay.
