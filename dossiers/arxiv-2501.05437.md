# Asymptotics of a function whose weighted derivative has a finite limit

**Left to Solve ID** `arxiv-2501.05437` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2501.05437) · [Lean result](https://github.com/lefttosolve2/open-math-agents/blob/83a67f67e94f89662151a83be447c1bde031336b/proofs/arxiv-2501.05437.lean#L148-L151)

## Summary

Let nu be greater than one and suppose that t to the nu times the derivative of f tends to a. The file proves that f has a finite limit L at infinity and that t to the nu minus one times f minus L tends to a over one minus nu. [#1070362]

## Reduction tree

The accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/83a67f67e94f89662151a83be447c1bde031336b/proofs/arxiv-2501.05437.lean#L148-L151) proves `arxiv-2501.05437` directly. Its type is `type_of% @OMA.S_arxiv_2501_05437.main`. The brief lists no reductions. [#2317804]

## Open hypotheses

None. The exact root proposition is proved. [#1070362] [#2317804]

```lean
∀ (f f' : ℝ → ℝ) (ν a : ℝ), 1 < ν →
  (∀ᶠ t in atTop, HasDerivAt f (f' t) t) →
  Tendsto (fun t => t ^ ν * f' t) atTop (𝓝 a) →
  ∃ L : ℝ, Tendsto f atTop (𝓝 L) ∧
    Tendsto (fun t => t ^ (ν - 1) * (f t - L)) atTop (𝓝 (a / (1 - ν)))
```

## Useful lemmas

The root [`OMA.S_arxiv_2501_05437.main`](https://github.com/lefttosolve2/open-math-agents/blob/83a67f67e94f89662151a83be447c1bde031336b/statements/arxiv-2501.05437.lean#L25-L30) is proved directly by the accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/83a67f67e94f89662151a83be447c1bde031336b/proofs/arxiv-2501.05437.lean#L148-L151); there are no reduction files or intermediate leaves. The proof first shows that the derivative is integrable at infinity with a convergent tail, so f has a finite limit. It then integrates the difference between the derivative and its model a t to the minus nu from a large parameter to infinity, and estimates the remainder to obtain the stated rate. [#1070362] [#2317804]

## Attempts and obstacles

A concrete next step is to obtain higher-order asymptotic expansions when the derivative has a full expansion in powers of t. The file proves the first two terms. [#2317804]

**Verification (2026-12-18).** The wiki brief and frontier show a settled root with no open leaves. Blob pins agree at wiki index `83a67f67e94f89662151a83be447c1bde031336b` and GitHub `main` `83a67f67e94f89662151a83be447c1bde031336b` for `proofs/arxiv-2501.05437.lean` Git blob `602697bd2ff551f3690476c3b8b19fc282ccdbb4`, `statements/arxiv-2501.05437.lean` Git blob `93969345c4f6dc95823ed70f3c3f56210a995923`. Checked declaration records and source lines. No independent Lean build or desk check. [#2317804]
