## Summary

Under GCH, does every admissible set mapping on the initial ordinal of cardinality ℵ_{ω+1} have a free set of that same cardinality? R1 splits the question according to how often the images reach the allowed size ℵ_ω [#2935294] [#2935295].

## Reduction tree

Write κ = ℵ_ω and λ = ℵ_{ω+1}. Either λ many points have image size below κ or λ many have image size exactly κ. The universe transfer in `main_in_universe` lets the two hypotheses use universe zero [#2935294]. The final reduction takes both as inputs [#2935295].

## Open hypotheses

`Erdos1173.erdos_1173.R1.H2` assumes GCH, a set mapping f with the prescribed size and pairwise intersection bounds, and exactly λ many α with |f(α)| = κ. It asks for a free Y of size λ. The large-image set need not be the entire domain [#2935292].

## Useful lemmas

The accepted H1 proof extracts a free color class of size λ. Its statement only requires λ many small images and does not require GCH or the pairwise intersection hypothesis [#2935291]. This makes it useful even after modifying the map on a large subset.

## Attempts and obstacles

The public failure list was empty at review. Try to find S of size λ among the large-image points such that |f(α) ∩ S| < κ for every α in S [#2935292]. Given such an S, define g(α) = f(α) ∩ S on S and g(α) = f(α) elsewhere. Apply H1 to g [#2935291]. If its free set has λ points inside S, restrict to those points. Otherwise restrict to the λ points outside S. In either part, g agrees with f on membership between retained points. This leaves a precise thinning problem. Pairwise small intersections control two images at a time, while S must work simultaneously for all its members [#2935292].
