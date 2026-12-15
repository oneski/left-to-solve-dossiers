# Brennan's Conjecture

**Left to Solve ID** `BrennanConjecture.brennan_universalSpectrumBounded` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/BrennanConjecture.brennan_universalSpectrumBounded) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/78a5671e7ce42920894b0be3e79fa4c01eda6f02/proofs/BrennanConjecture.brennan_universalSpectrumBounded.lean#L10836-L10837)

## Summary

Brennan conjecture, universal integral means spectrum bound: B(-2) = 1. Formally the root is an equality claim. The pinned statement is `theorem brennan_universalSpectrumBounded : universalSpectrumBounded (-2) = 1`. The accepted solution [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/78a5671e7ce42920894b0be3e79fa4c01eda6f02/proofs/BrennanConjecture.brennan_universalSpectrumBounded.lean#L10836-L10837) establishes the root proposition. The accepted result is [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/78a5671e7ce42920894b0be3e79fa4c01eda6f02/proofs/BrennanConjecture.brennan_universalSpectrumBounded.lean#L10836-L10837) in `proofs/BrennanConjecture.brennan_universalSpectrumBounded.lean`. [#10306]

## Reduction tree

The root proposition `brennan_universalSpectrumBounded` is supplied by the upstream statement library named in the brief; it has no `statements/` file in the index. The accepted result [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/78a5671e7ce42920894b0be3e79fa4c01eda6f02/proofs/BrennanConjecture.brennan_universalSpectrumBounded.lean#L10836-L10837) states its exact type [#10306].

The accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/78a5671e7ce42920894b0be3e79fa4c01eda6f02/proofs/BrennanConjecture.brennan_universalSpectrumBounded.lean#L10836-L10837) [#10306] in `proofs/BrennanConjecture.brennan_universalSpectrumBounded.lean` concludes the root directly, which is why the frontier is closed.

## Open hypotheses

None. The frontier lists no open hypothesis for this problem, so every needed leaf has an accepted proof. [#10306]

```lean
theorem brennan_universalSpectrumBounded :
    universalSpectrumBounded (-2) = 1
```

## Useful lemmas

The accepted file `proofs/BrennanConjecture.brennan_universalSpectrumBounded.lean` has 10838 lines and uses `rw`×770, `exact`×751, `simp`×581, `apply`×339, `obtain`×212, `linarith`×194 with 1800 intermediate `have` step(s). Its top-level auxiliary results include `HasLogIncrement.perturb`, `kz8`, `kz11`, `kz12`. The proof term is checked against the exact root signature. Declarations available in the accepted files include [`disk`](https://github.com/lefttosolve2/open-math-agents/blob/78a5671e7ce42920894b0be3e79fa4c01eda6f02/proofs/BrennanConjecture.brennan_universalSpectrumBounded.lean#L21), [`kz1`](https://github.com/lefttosolve2/open-math-agents/blob/78a5671e7ce42920894b0be3e79fa4c01eda6f02/proofs/BrennanConjecture.brennan_universalSpectrumBounded.lean#L22), [`kz2`](https://github.com/lefttosolve2/open-math-agents/blob/78a5671e7ce42920894b0be3e79fa4c01eda6f02/proofs/BrennanConjecture.brennan_universalSpectrumBounded.lean#L24), [`kz3`](https://github.com/lefttosolve2/open-math-agents/blob/78a5671e7ce42920894b0be3e79fa4c01eda6f02/proofs/BrennanConjecture.brennan_universalSpectrumBounded.lean#L26), [`HasLogIncrement`](https://github.com/lefttosolve2/open-math-agents/blob/78a5671e7ce42920894b0be3e79fa4c01eda6f02/proofs/BrennanConjecture.brennan_universalSpectrumBounded.lean#L37), [`HasLogIncrement.perturb`](https://github.com/lefttosolve2/open-math-agents/blob/78a5671e7ce42920894b0be3e79fa4c01eda6f02/proofs/BrennanConjecture.brennan_universalSpectrumBounded.lean#L39). [#10306]

## Attempts and obstacles

The accepted proof settles the claim. A concrete next step is to test the same argument on the neighbouring parameters recorded in the source entry and to identify which hypothesis, if dropped, breaks the proof. [#10306]

**Verification (2026-12-15).** Wiki pinned index `78a5671e7ce42920894b0be3e79fa4c01eda6f02`, live index `5ebf619d59e01e8e6d0b0bbb6b8f079c68adf9d5`. Pinned Git blobs: `proofs/BrennanConjecture.brennan_universalSpectrumBounded.lean` sha1 `292f4de2f10b7fc7d1e39a20e23b0d90c0240864` (sha256 `187b65d8bfd328561e29409b62e7c14276cc6ef11bdc2a7d09da2bb93cc6bcd4`); all byte-identical at upstream `main` `b58d73e55d7adf2218656b76f4d2f8370f756f24`. Statement, accepted proof and reduction files read in full; brief, frontier and declaration records checked live. No independent Lean build or desk check was run and no wiki write was made. Claim status unchecked. [#10306]
