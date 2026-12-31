# Open Quantum Problem 13: Mutually unbiased bases — mutuallyUnbiasedBases

**Left to Solve ID** `OpenQuantumProblem13.mutuallyUnbiasedBases` · [Wiki problem](https://wiki.lefttosolve.com/problem/OpenQuantumProblem13.mutuallyUnbiasedBases) · [Lean statement in the brief](https://wiki.lefttosolve.com/api/brief/OpenQuantumProblem13.mutuallyUnbiasedBases)

For each d ≥ 2 the target identifies a maximum size for a family of mutually unbiased orthonormal bases in complex dimension d. [#4273394]

## Reduction and accepted work

The root proof [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/997466b554aee0637d4848ce6c41a5da3d4879ee/proofs/OpenQuantumProblem13.mutuallyUnbiasedBases.lean#L1147-L1156) [#4273394] establishes, under the answer equality below, the statement for `OpenQuantumProblem13.mutuallyUnbiasedBases`. Its exported type is

```lean
OpenQuantumProblem13.mutuallyUnbiasedBases.answer = OMA.answer → type_of% @OpenQuantumProblem13.mutuallyUnbiasedBases
```


A separate result available in the same file is [`MUBCalc.segment_cell`](https://github.com/lefttosolve2/open-math-agents/blob/997466b554aee0637d4848ce6c41a5da3d4879ee/proofs/OpenQuantumProblem13.mutuallyUnbiasedBases.lean#L313-L342) [#4273390]. Its precise inputs matter for reuse.

```lean
(hd : stable qs) (hx : x ∈ cell e false qs s) (hy : y ∈ cell e true qs s) : uIoo x y ⊆ cell e false qs s
```

## Remaining Lean goal

The [frontier](https://wiki.lefttosolve.com/api/frontier/OpenQuantumProblem13.mutuallyUnbiasedBases) lists no open leaf. The indexed target for this result is [#4273394].

```lean
theorem mutuallyUnbiasedBases (d : ℕ) (hd : 2 ≤ d) :
    IsMaxMUBCount d (mutuallyUnbiasedBases.answer d)
```

## Proof lead

Suggested reuse (unverified). Split IsMaxMUBCount into attainment and the upper bound. When specializing to one dimension parameter d, transport the answer function along the supplied equality before evaluating at d. An abstract maximum alone gives no numerical formula for d = 6. [#4273394]

## Verification

2026-12-31 · Wiki index `997466b554aee0637d4848ce6c41a5da3d4879ee`. Checked the brief, frontier, declaration status and pinned source for `proofs/OpenQuantumProblem13.mutuallyUnbiasedBases.lean`. No local Lean replay. [#4273394]
