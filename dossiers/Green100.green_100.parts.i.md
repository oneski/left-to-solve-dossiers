## Summary

The [accepted Lean theorem](https://github.com/lefttosolve2/open-math-agents/blob/9bf8f472f9c6deff5071375bafd4b51a29df747c/proofs/Green100.green_100.parts.i.lean) [#2876669] negates the assertion that every group is sofic. [Green 100(i)](https://lefttosolve.com/p/Green100.green_100.parts.i) concerns approximation by permutations. Part (ii) asks about hyperlinearity and requires a separate argument. The previous dossier also points to [Fournier-Facio](https://arxiv.org/abs/2608.02025) for another approach.

## Reduction tree

The direct solution ends by applying the assumed universal soficity to its constructed group [#2876669]. An alternative reduction [#958953] exhibits an injective nonsurjective linear cellular map over a finite field [#958951]. Soficity of the underlying group would force every injective map of that form to be surjective [#958952].

The witness reduction [#958947] starts with square matrices of positive size over K[L] satisfying AB = 1 and BA ≠ 1 [#958944]. The transfer [#958945] yields elements a,b of K[L × Λ] with ab = 1 and ba ≠ 1 for a finite group Λ. Keep the hypothesis |K| ≥ 3 for this step.

## Open hypotheses

The frontier is closed. All six inputs are solved. Neither the cellular argument nor the root conclusion [#2876669] identifies a failure of hyperlinearity.

## Useful lemmas

For Tₐ(x)(g) = Σᵤ aᵤ x(gu), expanding the finite sums gives TₐTᵦ = Tₐᵦ, in that order. Evaluating at the identity on the indicator of u recovers aᵤ. Thus TₐTᵦ is the identity and Tᵦ is injective. If Tᵦ were onto, TᵦTₐ would also be the identity, forcing ba = 1 by faithfulness [#958947].

## Attempts and obstacles

The second reduction [#958950] compares two inequalities on the same good set U of permutation coordinates. Soficity gives k(n−|U|) < n for each finite test set F and k [#958948]. A one-sided inverse defect supplies F and k forcing n ≤ k(n−|U|) [#958949]. Identity, injectivity on F and multiplication of pairs in F must hold at every coordinate in U. Requiring exact multiplication everywhere would change the approximation problem.
