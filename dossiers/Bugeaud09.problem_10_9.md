## Summary

The reduction would exclude Mahler Z-numbers from a strict lower bound for the oscillation at 3/2. [#2817499]

## Reduction tree

H2 is proved. FractionalOscillation.bound gives an upper bound of one half from a putative Z-number. The reduction applies H2 to the still open H1. [#2817499] [#2817498]

## Open hypotheses

**Bugeaud09.problem_10_9.R1.H1** [#2817497]

```lean
(1 : ℝ) / 2 < Mahler32.Ω (3 / 2)
```

## Useful lemmas

Accepted proof files for [Bugeaud09.problem_10_9.R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/ce786d3d73e2f20428188798c27a3e85df8d53b6/proofs/Bugeaud09.problem_10_9.R1.H2.lean). [#2817498]

## Attempts and obstacles

The public failure list was empty at review. A possible route is to extract a positive uniform margin above one half before passing to the infimum defining the oscillation. Pointwise strict inequalities alone need not survive taking an infimum. [#2817497]
