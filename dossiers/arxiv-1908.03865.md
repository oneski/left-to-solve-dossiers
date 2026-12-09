# Linking of three triangles in 3-space

**Left to Solve ID** `arxiv-1908.03865`

## Summary

An accepted Lean proof establishes the displayed target. [#286158]

The formal target is `OMA.S_arxiv_1908_03865.main`. [#1065091] [Pinned statement](https://github.com/lefttosolve2/open-math-agents/blob/0b8b2cf95134ba80ad68fb567f97de47e692f89a/statements/arxiv-1908.03865.lean#L138-L140)

```lean
∀ L : Fin 3 → Set E, IsTriangleSet L → IsTrivial L ∨ IsBorromean L ∨ IsOfType 1 L ∨ IsOfType 2 L ∨ IsOfType 3 L
```

## Reduction tree

The accepted certificate acts directly on the root statement. The direct root certificate is `OMA.solution` in `proofs/arxiv-1908.03865.lean`. [#286158] [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/0b8b2cf95134ba80ad68fb567f97de47e692f89a/proofs/arxiv-1908.03865.lean#L6838-L6839)

## Open hypotheses

The root is closed and there are no remaining hypotheses on this direct route. [#286158]

## Useful lemmas

The direct root certificate is `OMA.solution` in `proofs/arxiv-1908.03865.lean`. [#286158] [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/0b8b2cf95134ba80ad68fb567f97de47e692f89a/proofs/arxiv-1908.03865.lean#L6838-L6839)

The root certificate invokes the formal classification theorem Arxiv190803865.arxiv_1908_03865. Its conclusion is the disjunction of the trivial, Borromean and three numbered configurations, under the triangle-set hypothesis.

Selected lines from the accepted proof body identify the formal steps used in the certificate.

```lean
theorem OMA.solution : type_of% @OMA.S_arxiv_1908_03865.main :=
  Arxiv190803865.arxiv_1908_03865
```

## Attempts and obstacles

The failure history returned no recorded attempts for this problem. [Failure records](https://wiki.lefttosolve.com/api/failures?target=arxiv-1908.03865)

### Verification

The live index marked the root solved and the linked certificate proved. The certificate target and relation were checked against the root. The pinned proof source is linked above. The accepted Lean proof was inspected through the wiki record. No separate local Lean run was performed.
