# Erdős Problem 929 — i

**Left to Solve ID** `Erdos929.erdos_929.parts.i`

The threshold measures when a divisibility pattern on consecutive integers has positive density. See the [wiki](https://wiki.lefttosolve.com/problem/Erdos929.erdos_929.parts.i) and the pinned solution declaration for the root [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/proofs/Erdos929.erdos_929.parts.i.lean#L242-L252) [#3752258].

## Reduction and accepted work

[`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/proofs/Erdos929.erdos_929.parts.i.lean#L242-L252) [#3752258] supplies the answer-dependent proof of the root directly (`Erdos929.erdos_929.parts.i.answer = OMA.answer → type_of% @Erdos929.erdos_929.parts.i`).

## Remaining Lean goal

The indexed frontier lists no remaining leaf. The root is marked settled.

## Proof lead

Independent check of the indexed argument (unverified) — For a fixed finite list of divisibility tests, take their least common multiple as period and count admissible residues. Isolate the error from any discarded tests.

## Verification

2026-12-26 · Wiki index `8f28ef159670fc0b6fca72fc12a84ca132752313`. Checked the brief and frontier against pinned declaration records. No full proof replay or Lean compilation.
