# Erdős Problem 507 — equivalent

**Left to Solve ID** `Erdos507.erdos_507.equivalent`

Estimate the smallest triangle area forced by n points in the unit disk up to asymptotic equivalence.

[Lean statement](https://wiki.lefttosolve.com/api/brief/Erdos507.erdos_507.equivalent) · [Wiki problem](https://wiki.lefttosolve.com/problem/Erdos507.erdos_507.equivalent)

## Reduction and accepted work

[`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/2607008ea4c5c0fc1a0a86f1c1205dac8ed08fe2/proofs/Erdos507.erdos_507.equivalent.lean#L643-L647) [#3858796] establishes the formal statement with type `Erdos507.erdos_507.equivalent.answer = OMA.answer → type_of% @Erdos507.erdos_507.equivalent`.

## Remaining Lean goal

The indexed frontier is closed with no remaining leaves. The proposition considered was

~~~lean
theorem erdos_507.equivalent:
    α ~[atTop] erdos_507.equivalent.answer
~~~

## Proof lead

Suggested check of the settled result (unverified in Lean). Check the answer equality before interpreting the estimate. Eventual equality of the proposed comparison function with α would itself suffice by eventual congruence, so inspect the answer definition for an independent scale before extracting a geometric bound.

## Verification

2026-12-28 · Wiki index `2607008ea4c5c0fc1a0a86f1c1205dac8ed08fe2`. Compared the [brief](https://wiki.lefttosolve.com/api/brief/Erdos507.erdos_507.equivalent) with the [frontier](https://wiki.lefttosolve.com/api/frontier/Erdos507.erdos_507.equivalent). Evidence is from indexed declarations and signatures. No local proof replay.
