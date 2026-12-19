# Erdős Problem 669 — k two

**Left to Solve ID** `Erdos669.erdos_669.variants.k_two` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos669.erdos_669.variants.k_two)

## Summary

For every $n$, both `maxLinesExactly 2 n` and `maxLinesAtLeast 2 n` equal $\\binom{n}{2}$, so a configuration of $n$ points determines at most that many lines with exactly two points and the bound is attained. [#2737522]

The statement is imported; see the [wiki brief](https://wiki.lefttosolve.com/api/brief/Erdos669.erdos_669.variants.k_two).

## Reduction tree

The frontier marks the root settled. No open leaf is required.

- [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/d0fc3b2d3d52e85c366d9ee3ebb195e1a59b141a/proofs/Erdos669.erdos_669.variants.k_two.lean#L8-L53) [#2737522] (proved) establishes `type_of% @Erdos669.erdos_669.variants.k_two`.

## Open hypotheses

No open hypothesis remains in the current brief.

## Useful lemmas

Settled directly: there is no reduction file and no open leaf. The goal is the single accepted declaration `OMA.solution` (proved) in [`proofs/Erdos669.erdos_669.variants.k_two.lean`](https://github.com/lefttosolve2/open-math-agents/blob/d0fc3b2d3d52e85c366d9ee3ebb195e1a59b141a/proofs/Erdos669.erdos_669.variants.k_two.lean) [#2737522], whose body is `type_of% @Erdos669.erdos_669.variants.k_two`. The proof file defines 1 source file(s) and no indexed hypothesis is left open.

The proof places the $n$ points on a parabola: any pair spans a line, and `maxLinesExactly 2 n` counts those spanned lines by the pair that spans them. The reverse inequality uses that a line meets a parabola in at most two points, so the pair is recovered by intersection.

## Attempts and obstacles

The construction is extremal for exact pairs but not unique; a concrete next step is to classify the configurations attaining $\\binom n2$, which the parabola argument already nearly provides since equality forces every pair-line to be a secant. [#2737522]

Reviewed 2026-12-19 at wiki index `d0fc3b2d3d52e85c366d9ee3ebb195e1a59b141a` against upstream main `50ed7a46fcbfc21ea533e3ade98a19a680f87eef`. Source scan of the pinned files: `proofs/Erdos669.erdos_669.variants.k_two.lean` 53 lines, 0 sorry, 0 axiom, 0 native_decide. The statements and statuses above come from the live brief and frontier at that index; earlier prose and any pending-submission records from earlier reviews were not carried forward unless time-independent. Source review only, without a local Lean run.
