# The asymptotic count for Erdős Problem 878 part four

**Left to Solve ID** `Erdos878.erdos_878.parts.iv` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos878.erdos_878.parts.iv) · [Lean result](https://github.com/lefttosolve2/open-math-agents/blob/3c9f06b3cab9ec0377c25dba1f31d92784121c90/proofs/Erdos878.erdos_878.parts.iv.lean#L9590-L9593)

The file proves part four of Erdős Problem 878: the number of n below x for which the cofactor function f agrees with its maximal variant F has an asymptotic formula, stated as an equivalence at infinity with the explicitly defined answer function. This is the counting estimate for coincidences rather than a bound on a single value. [#207748]

## Reduction and accepted work

No reduction files or intermediate leaves are recorded for this problem. The root proposition is proved directly by the accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/3c9f06b3cab9ec0377c25dba1f31d92784121c90/proofs/Erdos878.erdos_878.parts.iv.lean#L9590-L9593) in `proofs/Erdos878.erdos_878.parts.iv.lean`, whose type is `type_of% @Erdos878.erdos_878.parts.iv`. The accepted proof reduces to a large internal development Erdos878PartIV.part_iv, which is a port of an external Apache-licensed formalization and of the quantitative prime number theorem port already used for Erdős 983. The ported layer supplies derivative and change-of-variable results for real-valued functions, Haar-measure integration identities, and support estimates for derivatives, while the final step is a single invocation of the part-four theorem under the hypothesis identifying the answer function. [#207748]

## Remaining Lean goal

None. The exact root proposition is proved by the accepted result. [#207748]

## Proof lead

A concrete next step is to remove the hypothesis equating the answer function with the internal asymptotic expression, that is, to evaluate the coincience density explicitly. A second target is an effective error term, since the present statement only gives asymptotic equivalence. [#207748]

## Verification

**Verification (2026-12-15).** Wiki index `3c9f06b3cab9ec0377c25dba1f31d92784121c90`. Pinned Git blob `proofs/Erdos878.erdos_878.parts.iv.lean` sha1 `d0a5a611095b31a391b038f553b54a2be7dfccbf` (sha256 `fd48475a4002cdb61e2da7cb627dfbea3ffdcb24059a0b1a09853eee415065a6`), byte-identical at upstream `main` `a6690222938ba0ea3886baff6e8fb988a06adf1b` and at the served declaration revision. Brief and frontier checked live; problem record title and Lean statement consulted. Accepted proof read through its full declaration structure and the principal steps of the final argument; No independent Lean build or desk check was run and no wiki write was made. [#207748]
