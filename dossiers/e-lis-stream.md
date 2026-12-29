# Polylog-space one-pass streaming estimate of LIS length

**Left to Solve ID** `e-lis-stream`

Estimate increasing subsequence length to within a factor of two in one pass with polylogarithmic memory. [main](https://github.com/lefttosolve2/open-math-agents/blob/2607008ea4c5c0fc1a0a86f1c1205dac8ed08fe2/statements/e-lis-stream.lean#L72-L74) [#3928635] · [Wiki](https://wiki.lefttosolve.com/problem/e-lis-stream) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/2607008ea4c5c0fc1a0a86f1c1205dac8ed08fe2/statements/e-lis-stream.lean#L72-L74)

## Reduction and accepted work

The brief lists only the statement [main](https://github.com/lefttosolve2/open-math-agents/blob/2607008ea4c5c0fc1a0a86f1c1205dac8ed08fe2/statements/e-lis-stream.lean#L72-L74) [#3928635]. No indexed reduction or accepted proof splits this target.

## Remaining Lean goal

`e-lis-stream` [main](https://github.com/lefttosolve2/open-math-agents/blob/2607008ea4c5c0fc1a0a86f1c1205dac8ed08fe2/statements/e-lis-stream.lean#L72-L74) [#3928635]

Indexed signature

```lean
∃ s : ℕ → ℕ, Polylog s ∧ ∀ n : ℕ, 1 ≤ n → Randomized n (s n)
```

## Proof lead

Proposed approach (unverified). Track approximate minimum tails at geometric length scales. Prove every retained length has a subsequence witness, then charge discarded extensions along a fixed optimum. The difficult bound is total loss at most half with probability two thirds for each input.

## Verification

2026-12-28 · Wiki index `2607008ea4c5c0fc1a0a86f1c1205dac8ed08fe2`. [Brief](https://wiki.lefttosolve.com/api/brief/e-lis-stream) and pinned declaration records [main](https://github.com/lefttosolve2/open-math-agents/blob/2607008ea4c5c0fc1a0a86f1c1205dac8ed08fe2/statements/e-lis-stream.lean#L72-L74) [#3928635]. Signatures may be abbreviated by the index. No independent Lean replay or live desk check.
