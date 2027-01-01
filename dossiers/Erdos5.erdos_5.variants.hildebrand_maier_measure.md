# Erdős Problem 5 — hildebrand maier measure

**Left to Solve ID** `Erdos5.erdos_5.variants.hildebrand_maier_measure`

The measure of the limit points in [0,T] admits a positive linear lower bound for all sufficiently large T.

[Lean statement](https://wiki.lefttosolve.com/api/brief/Erdos5.erdos_5.variants.hildebrand_maier_measure) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos5.erdos_5.variants.hildebrand_maier_measure)

## Reduction and accepted work

The direct [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/b0560607ebf4a0b15d7f3c9ffe2a32aaaa8fd3c1/proofs/Erdos5.erdos_5.variants.hildebrand_maier_measure.lean#L19428-L19434) proves the root [#4162470]. Its indexed type is `type_of% @Erdos5.erdos_5.variants.hildebrand_maier_measure`.

## Remaining Lean goal

The [frontier](https://wiki.lefttosolve.com/api/frontier/Erdos5.erdos_5.variants.hildebrand_maier_measure) is settled with no required open leaf. The direct result [#4162470] bypasses the alternative reductions.

## Proof lead

The second reduction assembles four inner steps before applying step_R2_H1_R1_H2 and finally step_R2_H2. For reuse retain the order of quantifiers in the result. One positive constant must work eventually, so choosing a separate lower bound after fixing T would not recover this statement. [#4162470]

## Verification

Checked 2026-12-31 at wiki index `b0560607ebf4a0b15d7f3c9ffe2a32aaaa8fd3c1` against the public record, [brief](https://wiki.lefttosolve.com/api/brief/Erdos5.erdos_5.variants.hildebrand_maier_measure), frontier and pinned proof source. No independent Lean replay was run.
