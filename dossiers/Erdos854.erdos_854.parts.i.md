# The first missing even primorial gap

**Left to Solve ID** `Erdos854.erdos_854.parts.i`

Estimate the smallest even spacing absent among consecutive reduced residues modulo the product of the first k primes. [Lean target](https://github.com/lefttosolve2/open-math-agents/blob/d8db06e15668eaf18ef2f17897ffd406e2c8cc39/proofs/Erdos854.erdos_854.parts.i.lean#L1447-L1454) [#4529687] · [Wiki](https://wiki.lefttosolve.com/problem/Erdos854.erdos_854.parts.i)

## Reduction and accepted work

The proof defines the answer through LocalPatterns.first. After rewriting the answer parameter, first_eq identifies the two quantities for k ≥ 3. Eventual equality gives asymptotic equivalence and then the requested Θ relation. [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/d8db06e15668eaf18ef2f17897ffd406e2c8cc39/proofs/Erdos854.erdos_854.parts.i.lean#L1447-L1454) [#4529687].

## Remaining Lean goal

The frontier is closed with no required leaves. [Answer-dependent theorem](https://github.com/lefttosolve2/open-math-agents/blob/d8db06e15668eaf18ef2f17897ffd406e2c8cc39/proofs/Erdos854.erdos_854.parts.i.lean#L1447-L1454) [#4529687].

## Proof lead

Reuse first_eq before any asymptotic argument. To compare a new estimate for the local sieve with the original gap statistic, transport its inequalities only on the tail k ≥ 3. This avoids imposing conventions for the first two primorials.

## Verification

2026-12-31 · Wiki index `d8db06e15668eaf18ef2f17897ffd406e2c8cc39`. Compared the brief, [frontier](https://wiki.lefttosolve.com/api/frontier/Erdos854.erdos_854.parts.i) and pinned Lean source. No local Lean replay. The proposed follow-up is unverified.
