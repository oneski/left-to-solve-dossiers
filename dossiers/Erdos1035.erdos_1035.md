# Erdős Problem 1035

**Left to Solve ID** `Erdos1035.erdos_1035`

Find a fixed positive density margin guaranteeing a spanning hypercube in every sufficiently dense graph of the exact cube order.

[Lean statement](https://wiki.lefttosolve.com/api/brief/Erdos1035.erdos_1035) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos1035.erdos_1035)

## Reduction and accepted work

The direct [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/b0560607ebf4a0b15d7f3c9ffe2a32aaaa8fd3c1/proofs/Erdos1035.erdos_1035.lean#L4491-L4528) proves the root [#3841168]. Its indexed type is `type_of% @Erdos1035.erdos_1035`.

## Remaining Lean goal

The [frontier](https://wiki.lefttosolve.com/api/frontier/Erdos1035.erdos_1035) is settled with no required open leaf. The direct result [#3841168] bypasses the alternative reductions.

## Proof lead

The proof develops large_placements and spans_of_placements. The final adjacency check reduces a hypercube edge to one differing coordinate and proves that the disagreement finset is its singleton. For a different cube encoding, that singleton correspondence is the bridge to verify. [#3841168]

## Verification

Checked 2026-12-31 at wiki index `b0560607ebf4a0b15d7f3c9ffe2a32aaaa8fd3c1` against the public record, [brief](https://wiki.lefttosolve.com/api/brief/Erdos1035.erdos_1035), frontier and pinned proof source. No independent Lean replay was run.
