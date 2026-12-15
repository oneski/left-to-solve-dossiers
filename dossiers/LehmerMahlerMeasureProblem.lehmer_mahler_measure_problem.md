# LehmerMahlerMeasureProblem.lehmer_mahler_measure_problem

**Left to Solve ID** `LehmerMahlerMeasureProblem.lehmer_mahler_measure_problem` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/LehmerMahlerMeasureProblem.lehmer_mahler_measure_problem)

## Summary

Establish a degree-independent gap above one for the Mahler measures under consideration. The root is imported. See the [wiki brief](https://wiki.lefttosolve.com/api/brief/LehmerMahlerMeasureProblem.lehmer_mahler_measure_problem) and the pinned reduction target below.

`LehmerMahlerMeasureProblem.lehmer_mahler_measure_problem`

## Reduction tree

The nonreciprocal estimate, monic reduction and degree-four gap are proved. The remaining reciprocal monic polynomials have constant term one and even degree at least six. [LehmerMahlerMeasureProblem.lehmer_mahler_measure_problem.R1](https://github.com/lefttosolve2/open-math-agents/blob/b685455f3de84776c1fc04cdcbd19151351a4030/reductions/LehmerMahlerMeasureProblem.lehmer_mahler_measure_problem.R1.lean#L136-L145) [#964805] derives its target conditionally from `H1 → H2`. [LehmerMahlerMeasureProblem.lehmer_mahler_measure_problem.R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/b685455f3de84776c1fc04cdcbd19151351a4030/reductions/LehmerMahlerMeasureProblem.lehmer_mahler_measure_problem.R1.H2.R1.lean#L42-L43) [#964794] derives its target conditionally from `H1 → H2 → OMA.R_LehmerMahlerMeasureProblem_lehmer_mahler_measure_problem_R1.H2`. [LehmerMahlerMeasureProblem.lehmer_mahler_measure_problem.R1.H2.R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/b685455f3de84776c1fc04cdcbd19151351a4030/reductions/LehmerMahlerMeasureProblem.lehmer_mahler_measure_problem.R1.H2.R1.H2.R1.lean#L37-L48) [#2476269] derives its target conditionally from `H1 → H2 → OMA.R_LehmerMahlerMeasureProblem_lehmer_mahler_measure_problem_R1_H2_R1.H2`. [Accepted proof of LehmerMahlerMeasureProblem.lehmer_mahler_measure_problem.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/b685455f3de84776c1fc04cdcbd19151351a4030/proofs/LehmerMahlerMeasureProblem.lehmer_mahler_measure_problem.R1.H1.lean#L1083-L1093) [#964795] [Accepted proof of LehmerMahlerMeasureProblem.lehmer_mahler_measure_problem.R1.H2.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/b685455f3de84776c1fc04cdcbd19151351a4030/proofs/LehmerMahlerMeasureProblem.lehmer_mahler_measure_problem.R1.H2.R1.H1.lean#L264-L302) [#964792] [Accepted proof of LehmerMahlerMeasureProblem.lehmer_mahler_measure_problem.R1.H2.R1.H2.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/b685455f3de84776c1fc04cdcbd19151351a4030/proofs/LehmerMahlerMeasureProblem.lehmer_mahler_measure_problem.R1.H2.R1.H2.R1.H1.lean#L116-L149) [#2476267]

## Open hypotheses

- [`LehmerMahlerMeasureProblem.lehmer_mahler_measure_problem.R1.H2.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/b685455f3de84776c1fc04cdcbd19151351a4030/reductions/LehmerMahlerMeasureProblem.lehmer_mahler_measure_problem.R1.H2.R1.H2.R1.lean#L31-L35) [#2476268]

  `∃ c : ℝ, 1 < c ∧ ∀ f : ℤ[X], f.Monic → Irreducible f → f.reverse = f → f.coeff 0 = 1 → Even f.natDegree → 6 ≤ f.natDegree → 1 < LehmerMahlerMeasureProblem.mahlerMeasureZ f → c ≤ LehmerMahlerMeasureProblem.mahlerMeasureZ f`

## Useful lemmas

The selected route uses `LehmerMahlerMeasureProblem.lehmer_mahler_measure_problem.R1`, `LehmerMahlerMeasureProblem.lehmer_mahler_measure_problem.R1.H2.R1`, `LehmerMahlerMeasureProblem.lehmer_mahler_measure_problem.R1.H2.R1.H2.R1`. Other indexed declarations include [H2 (open)](https://github.com/lefttosolve2/open-math-agents/blob/b685455f3de84776c1fc04cdcbd19151351a4030/reductions/LehmerMahlerMeasureProblem.lehmer_mahler_measure_problem.R1.lean#L40-L42) [#964796], [H2 (open)](https://github.com/lefttosolve2/open-math-agents/blob/b685455f3de84776c1fc04cdcbd19151351a4030/reductions/LehmerMahlerMeasureProblem.lehmer_mahler_measure_problem.R1.H2.R1.lean#L36-L40) [#964793], [H1 (solved)](https://github.com/lefttosolve2/open-math-agents/blob/b685455f3de84776c1fc04cdcbd19151351a4030/reductions/LehmerMahlerMeasureProblem.lehmer_mahler_measure_problem.R1.lean#L34-L37) [#964795], [H1 (solved)](https://github.com/lefttosolve2/open-math-agents/blob/b685455f3de84776c1fc04cdcbd19151351a4030/reductions/LehmerMahlerMeasureProblem.lehmer_mahler_measure_problem.R1.H2.R1.lean#L27-L34) [#964792], [H1 (solved)](https://github.com/lefttosolve2/open-math-agents/blob/b685455f3de84776c1fc04cdcbd19151351a4030/reductions/LehmerMahlerMeasureProblem.lehmer_mahler_measure_problem.R1.H2.R1.H2.R1.lean#L23-L27) [#2476267]. [#964805] [#964794] [#2476269]

## Attempts and obstacles

Proposed approach, unverified. Pair reciprocal roots and express the polynomial as X to half its degree times an integer polynomial in X plus its inverse. For a real trace outside the interval from minus two to two, the larger modulus is explicit from the quadratic formula. Uniform control must also cover complex traces and traces approaching the endpoints as degree grows. [#2476268]

Reviewed 2026-12-15 UTC at wiki index `b685455f3de84776c1fc04cdcbd19151351a4030`. The source inventory and Git blobs agree with upstream main `1025069b9fd8922c0fd0dcbdf26ab656bee4cfbd`. Checked `proofs/LehmerMahlerMeasureProblem.lehmer_mahler_measure_problem.lean`, `proofs/LehmerMahlerMeasureProblem.lehmer_mahler_measure_problem.R1.H2.R1.H2.R1.H2.lean`. No pending match for these paths at 2026-12-15T05:24:44.418Z. Source review only, without local Lean execution.
