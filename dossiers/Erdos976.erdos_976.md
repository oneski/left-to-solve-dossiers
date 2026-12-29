# Erdős Problem 976

**Left to Solve ID** `Erdos976.erdos_976`

Estimate the largest prime factor of the product of the first n positive-index values of an irreducible integer polynomial of degree at least two.

[Lean statement](https://wiki.lefttosolve.com/api/brief/Erdos976.erdos_976) · [Wiki problem](https://wiki.lefttosolve.com/problem/Erdos976.erdos_976)

## Reduction and accepted work

[`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/2607008ea4c5c0fc1a0a86f1c1205dac8ed08fe2/proofs/Erdos976.erdos_976.lean#L150-L170) [#3816943] establishes the formal statement with type `Erdos976.erdos_976.answer = OMA.answer → type_of% @Erdos976.erdos_976`.

## Remaining Lean goal

The indexed frontier is closed with no remaining leaves. The proposition considered was

~~~lean
theorem erdos_976 (f : ℤ[X]) (hf : Irreducible f) (hd : 2 ≤ f.natDegree) :
    (fun n ↦ (F f n : ℝ)) =Θ[atTop] erdos_976.answer f
~~~

## Proof lead

Suggested check of the settled result (unverified in Lean). For an independent upper comparison, bound each absolute value by the sum of absolute coefficients times n to the degree. Exclude integer roots by irreducibility and degree before using divisibility to bound the prime. The answer equality in the proof type matters for identifying the actual two-sided comparison.

## Verification

2026-12-28 · Wiki index `2607008ea4c5c0fc1a0a86f1c1205dac8ed08fe2`. Compared the [brief](https://wiki.lefttosolve.com/api/brief/Erdos976.erdos_976) with the [frontier](https://wiki.lefttosolve.com/api/frontier/Erdos976.erdos_976). Evidence is from indexed declarations and signatures. No local proof replay.
