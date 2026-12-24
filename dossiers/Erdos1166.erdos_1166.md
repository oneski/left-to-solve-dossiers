# The planar random walk has polylogarithmically many favourite sites

**Left to Solve ID** `Erdos1166.erdos_1166`

For simple random walk on ℤ², a favourite site at time k is a most-visited point up to time k. The problem asks whether the union of the favourite sets up to time n almost surely has size at most (log n)^C for some constant C and all large n. The answer is yes. See the [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/1166.lean#L105) and the [wiki problem page](https://wiki.lefttosolve.com/problem/Erdos1166.erdos_1166).

## Reduction and accepted work

The [`root proof`](https://github.com/lefttosolve2/open-math-agents/blob/e4c44277e4b78c5dd82c9318493a8994fb840871/proofs/Erdos1166.erdos_1166.lean), credited to @koolkao, obtains C = 5 and avoids the hardest published input. It has two parts:

- the Erdős–Taylor bound that the maximal local time up to n is O((log n)²), inlined from the accepted sibling proof;
- a two-step "blip insertion" estimate for the number of favourite sites at a bounded time. Borel–Cantelli and grouping by local-time level then control the whole union.

The earlier plan in [`.R1`](https://github.com/lefttosolve2/open-math-agents/blob/e4c44277e4b78c5dd82c9318493a8994fb840871/reductions/Erdos1166.erdos_1166.R1.lean) used the theorem of Hao, Li, Okada and Zheng (arXiv:2409.00995) that the favourite set eventually has at most three points. Its other two hypotheses are proved in [`.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/e4c44277e4b78c5dd82c9318493a8994fb840871/proofs/Erdos1166.erdos_1166.R1.H2.lean) and [`.R1.H3`](https://github.com/lefttosolve2/open-math-agents/blob/e4c44277e4b78c5dd82c9318493a8994fb840871/proofs/Erdos1166.erdos_1166.R1.H3.lean). The deep one was divided again in [`.R1.H1.R1`](https://github.com/lefttosolve2/open-math-agents/blob/e4c44277e4b78c5dd82c9318493a8994fb840871/reductions/Erdos1166.erdos_1166.R1.H1.R1.lean), where recurrence and the infinitely recurring three-way ties are proved.

## Remaining Lean goal

None for this statement. Unproved leaves that sit only on alternative routes, and are not needed for the root: `Erdos1166.erdos_1166.R1.H1.R1.H2`.

## Proof lead

The interesting unfinished work is the exact "three favourite sites" theorem, not the polylogarithmic bound. Its missing step is `Erdos1166.erdos_1166.R1.H1.R1.H2`: summability over local-time heights of the probability of a four-way tie, corresponding to Proposition 4.7 of the paper. The blip estimate `prob_fav_bound` in the root file bounds how many sites tie on average, but it does not give decay in the height. A proof needs the multi-scale excursion comparison between favourite sites. A sensible first lemma is the version where the four sites are pairwise far apart, since decoupling of excursion counts is cleanest there.

## Verification

Checked 2026-12-24 against wiki index commit `e4c44277e4b78c5dd82c9318493a8994fb840871` and formal-conjectures commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. The wiki records the root as settled and lists no failure reports for it. I read the root statement, the hypothesis definitions of the reductions cited above, and the headers and `OMA.solution` signatures of the cited proofs (`proofs/Erdos1166.erdos_1166.lean`, `proofs/Erdos1166.erdos_1166.R1.H2.lean`, `proofs/Erdos1166.erdos_1166.R1.H3.lean`); a text search found no `sorry` or `axiom` in them. I did not recompile anything, and did not check upstream `main`, pending submissions or desk availability.
