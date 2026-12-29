# Open Quantum Problem 35: existence of absolutely maximally entangled pure states — oqp 35

**Left to Solve ID** `OpenQuantumProblem35.oqp_35`

Identify the pairs of party count and local dimension admitting absolutely maximally entangled states, both parameters at least two. [Wiki](https://wiki.lefttosolve.com/problem/OpenQuantumProblem35.oqp_35) · [Lean root record](https://github.com/lefttosolve2/open-math-agents/blob/df73b7cde6c2fee80b690c672b847dfd7dc5db4b/proofs/OpenQuantumProblem35.oqp_35.lean#L1148-L1154) [#3865098]

## Reduction and accepted work

The direct proof [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/df73b7cde6c2fee80b690c672b847dfd7dc5db4b/proofs/OpenQuantumProblem35.oqp_35.lean#L1148-L1154) [#3865098] has indexed type `OpenQuantumProblem35.oqp_35.answer = OMA.answer → type_of% @OpenQuantumProblem35.oqp_35`. After identifying the answer with the set defined by AMECert.passes, the proof applies AMECert.passes_iff at d ≥ 2 to establish membership equivalence for each pair (n,d). [#3865098]

## Remaining Lean goal

No open leaves remain in the indexed frontier. Indexed statement or extract [#3865098]

```lean
theorem oqp_35 :
    {nd : ℕ × ℕ | 2 ≤ nd.1 ∧ 2 ≤ nd.2 ∧ ExistsAME nd.1 nd.2} = oqp_35.answer
```

## Proof lead

Independent verification idea (unverified) — Test the answer on two parties using the normalized sum of equal-index basis tensors. Compute the reduced diagonal entries as 1/d and kill off-diagonal terms by orthogonality, checking both choices of traced party.

## Verification

2026-12-28 · Wiki index `df73b7cde6c2fee80b690c672b847dfd7dc5db4b`. Checked the brief and frontier against the pinned Lean source. No Lean compilation.
