# Erdős Problem 709

**Left to Solve ID** `Erdos709.erdos_709`

Determine the growth of the interval length multiplier needed to choose distinct multiples of n given integers. [#3860635]

[Lean solution signature](https://github.com/lefttosolve2/open-math-agents/blob/2607008ea4c5c0fc1a0a86f1c1205dac8ed08fe2/proofs/Erdos709.erdos_709.lean#L2469-L2475) [#3860635] · [Wiki problem](https://wiki.lefttosolve.com/problem/Erdos709.erdos_709)

## Reduction and accepted work

The root has no indexed reductions. [OMA.solution](https://github.com/lefttosolve2/open-math-agents/blob/2607008ea4c5c0fc1a0a86f1c1205dac8ed08fe2/proofs/Erdos709.erdos_709.lean#L2469-L2475) [#3860635] proves the root under identification of the answer placeholder with `OMA.answer`. The brief does not expand that answer. [#3860635]

## Remaining Lean goal

The frontier has no open leaves. The original target was [#3860635]

```lean
theorem erdos_709 : f =Θ[atTop] erdos_709.answer
```

## Proof lead

Independent audit suggestion (unverified) [#3860635]

Build a bipartite graph from divisors to interval positions. Hall’s condition needs a bound for each subfamily. For a subfamily count incidences at each position and use the square sum to control overlaps before dividing by the maximum divisor.

## Verification

2026-12-28 · Wiki index `2607008ea4c5c0fc1a0a86f1c1205dac8ed08fe2`. Checked the brief and frontier for `Erdos709.erdos_709` against the linked declaration records. No local Lean replay or independent main-branch check.
