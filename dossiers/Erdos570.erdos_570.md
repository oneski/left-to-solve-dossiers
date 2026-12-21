## Summary
For each k ≥ 3 and all sufficiently large m depending on k, every m-edge graph H without isolated vertices satisfies R(Cₖ,H) ≤ 2m+⌊(k−1)/2⌋. The [Lean solution](https://github.com/lefttosolve2/open-math-agents/blob/7b6fb0b28edfefc2ee2b6315f2a2a1498effc9eb/proofs/Erdos570.erdos_570.lean) [#2881922] addresses the general bound of [Cambie et al.](https://arxiv.org/abs/2601.10238). Isolates could inflate the order without increasing m.

## Reduction tree
R1 [#943857] combines the connected-target embedding [#943850] with a matching of exactly k edges [#943851], keeping component images disjoint. The first connected reduction [#943839] splits off bounded edge count [#943835], then small vertex count relative to √(2m) [#943836], then the two sides of the comparison (200k²+1)m < (200k²+2)|V(H)| [#943837] [#943838].

The other connected reduction [#943849] uses a path on 2k vertices in a second neighborhood to force a k-cycle when k ≥ 5 [#943840]. After controlling neighborhood sizes, [#943841] embeds H in the complement of the cycle-free color.

## Open hypotheses
All eight inputs are solved. The matching case admits a sharper all-size description, which does not remove the general theorem's threshold.

## Useful lemmas
Informally, for m ≥ 1 the matching answer is N = max(2m+⌊(k−1)/2⌋, m+k−1). If the matching number ν is below m, Tutte–Berge gives a deletion set of size s leaving o odd components with N+s = 2ν+o. Since o+s ≤ N, s ≤ ν. Thus at least k vertices remain and o ≥ ⌈k/2⌉+1. Select k vertices meeting that many components. The complementary multipartite graph has minimum degree at least ⌈k/2⌉, so Dirac gives the cycle.

## Attempts and obstacles
For the first lower bound use a clique of order 2m−1 plus ⌊(k−1)/2⌋ isolates in the matching color. In the complement every cycle uses at least half its vertices from those isolates. For the second join a clique of order m−1 to an independent set of order k−1. Every matching edge meets the clique and the complement has no k-cycle. The prior dossier reports eleven small cases through order seven and a local Lean check of the arithmetic after Tutte–Berge only. I did not rerun those checks or build Lean. No failures were listed.
