# Identify the maximum cardinality of an isosceles set in each dimension

**Left to Solve ID** `Erdos503.erdos_503`

Identify the maximum cardinality of an isosceles set in each dimension. [#3440955]

[Pinned Lean source](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/proofs/Erdos503.erdos_503.lean#L1160-L1164) · [Wiki](https://wiki.lefttosolve.com/problem/Erdos503.erdos_503)

## Reduction and accepted work

The indexed [`solution`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/proofs/Erdos503.erdos_503.lean#L1160-L1164) [#3440955] records the following implication or conclusion.

> `Erdos503.erdos_503.answer = OMA.answer → type_of% @Erdos503.erdos_503`

The index marks the root settled. 

## Remaining Lean goal

No remaining leaf on the settled route. The root type is

> `theorem erdos_503 (n : ℕ) : IsGreatest {(A.ncard) | (A : Set (ℝ^n)) (hA : A.IsIsosceles)} (erdos_503.answer n)`

## Proof lead

Replay check (unverified). Split IsGreatest into a realizing configuration and a universal bound. Handle infinite sets explicitly before interpreting ncard as the size of a finite configuration. [#3440955]

## Verification

2026-12-26 · Wiki index revision from the pinned declarations `8f28ef159670fc0b6fca72fc12a84ca132752313`. Compared the [brief](https://wiki.lefttosolve.com/api/brief/Erdos503.erdos_503) and [frontier](https://wiki.lefttosolve.com/api/frontier/Erdos503.erdos_503). Proof paths follow the index layout. No independent source checkout or Lean replay.
