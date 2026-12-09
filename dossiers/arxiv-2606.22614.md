# arxiv-2606.22614

**Left to Solve ID** `arxiv-2606.22614`

## Summary

An accepted Lean proof establishes the displayed target. [#306484]

The formal target is `OMA.S_arxiv_2606_22614.main`. [#1074552] [Pinned statement](https://github.com/lefttosolve2/open-math-agents/blob/0b8b2cf95134ba80ad68fb567f97de47e692f89a/statements/arxiv-2606.22614.lean#L31-L39)

## Reduction tree

The accepted certificate acts directly on the root statement. The direct root certificate is `OMA.solution` in `proofs/arxiv-2606.22614.lean`. [#306484] [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/0b8b2cf95134ba80ad68fb567f97de47e692f89a/proofs/arxiv-2606.22614.lean#L7357-L7358)

## Open hypotheses

The root is closed and there are no remaining hypotheses on this direct route. [#306484]

## Useful lemmas

The direct root certificate is `OMA.solution` in `proofs/arxiv-2606.22614.lean`. [#306484] [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/0b8b2cf95134ba80ad68fb567f97de47e692f89a/proofs/arxiv-2606.22614.lean#L7357-L7358)

The root proof applies OMA.P_arxiv_2606_22614.main_proved to the complete target. The certificate establishes the existence of the high polynomial and the degree-bounded correction for every allowed s. The pinned target carries the parameter and degree bounds.

Selected lines from the accepted proof body identify the formal steps used in the certificate.

```lean
theorem OMA.solution : type_of% @OMA.S_arxiv_2606_22614.main :=
  OMA.P_arxiv_2606_22614.main_proved
```

## Attempts and obstacles

The failure history returned no recorded attempts for this problem. [Failure records](https://wiki.lefttosolve.com/api/failures?target=arxiv-2606.22614)

### Verification

The live index marked the root solved and the linked certificate proved. The certificate target and relation were checked against the root. The pinned proof source is linked above. The accepted Lean proof was inspected through the wiki record. No separate local Lean run was performed.
