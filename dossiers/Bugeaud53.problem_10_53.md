# Temur's simultaneous entropy bound in base two

**Left to Solve ID** `Bugeaud53.problem_10_53` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Bugeaud53.problem_10_53) · [Lean result](https://github.com/lefttosolve2/open-math-agents/blob/60eafc3ba88882dbcc8ac77d90ba315b5e1c9dce/proofs/Bugeaud53.problem_10_53.lean#L697-L725)

## Summary

The file proves Problem 10.53 from Bugeaud's collection: there is an irrational real number whose continued-fraction entropy is below the logarithm of two and whose base-two entropy is below the logarithm of two. It is the base-two specialization of Temur's construction. [#10846]

## Reduction tree

The accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/60eafc3ba88882dbcc8ac77d90ba315b5e1c9dce/proofs/Bugeaud53.problem_10_53.lean#L697-L725) proves `Bugeaud53.problem_10_53` directly. Its type is `type_of% @Bugeaud53.problem_10_53`. The brief lists no reductions. [#10846]

## Open hypotheses

None. The exact root proposition is proved by the accepted result. [#10846]

## Useful lemmas

No reduction files or intermediate leaves are recorded for this problem. The root proposition is proved directly by the accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/60eafc3ba88882dbcc8ac77d90ba315b5e1c9dce/proofs/Bugeaud53.problem_10_53.lean#L697-L725) in `proofs/Bugeaud53.problem_10_53.lean`, whose type is `type_of% @Bugeaud53.problem_10_53`. The proof builds a nested sequence of dyadic prefix intervals that always avoids a single grid, using branch evaluations, length estimates, distortion bounds, and endpoint bookkeeping. The intersection point is irrational, its continued-fraction digits are decoded from the binary expansion, and an aligned-entropy estimate gives both entropy bounds with explicit constants including the factor one over one hundred fifty-four. [#10846]

## Attempts and obstacles

A concrete next step is the general base-b version, where the grid-avoidance argument must be adapted to non-dyadic digit systems. The prefix-tree machinery is written for base two and would need a general digit decoder. [#10846]

**Verification (2026-12-17).** The wiki brief and frontier show a settled root with no open leaves. The index at `60eafc3ba88882dbcc8ac77d90ba315b5e1c9dce` lists one proof file and no separate statement file. The accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/60eafc3ba88882dbcc8ac77d90ba315b5e1c9dce/proofs/Bugeaud53.problem_10_53.lean#L697-L725) has type `type_of% @Bugeaud53.problem_10_53`. Checked `proofs/Bugeaud53.problem_10_53.lean` (Git blob `6071fd7747ef0565d45520002493361491835eeb`, SHA-256 `b883f69afad83375c77fc424d50dbf1677f4390153f379a5141bb470be075aaa`) against the index and upstream `main` `2a087cba0fcfca94eb24bb8d79d085fc352f8b56`. No independent Lean build or desk check. [#10846]
