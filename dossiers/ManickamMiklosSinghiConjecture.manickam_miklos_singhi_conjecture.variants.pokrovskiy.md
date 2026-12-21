## Summary
The Pokrovskiy variant [#242995] asks for one natural C such that whenever k ≥ 1 and n ≥ Ck, every zero-sum real vector of length n has at least binom(n−1,k−1) nonnegative k-subsets. The [full theorem](https://github.com/lefttosolve2/open-math-agents/blob/7b6fb0b28edfefc2ee2b6315f2a2a1498effc9eb/proofs/ManickamMiklosSinghiConjecture.manickam_miklos_singhi_conjecture.lean) would give C = 4. The variant's own proof takes a different route.

## Reduction tree
The [variant assembly](https://github.com/lefttosolve2/open-math-agents/blob/7b6fb0b28edfefc2ee2b6315f2a2a1498effc9eb/proofs/ManickamMiklosSinghiConjecture.manickam_miklos_singhi_conjecture.variants.pokrovskiy.lean) [#242976] follows R1 [#966071]. The large-range bound handles n ≥ 8k² [#966068]. In the interval 10^46 k ≤ n < 8k², a cyclic family of k-sets indexed by a starting position, split and gap has at least k(k−1)² nonnegative indices [#966069].

## Open hypotheses
Both outer inputs and both nested inputs are solved. The intermediate range is possible only when 8k > 10^46, since k is positive.

## Useful lemmas
For a family indexed by I, suppose every permutation yields at least d nonnegative indices. Double counting over permutations gives d binom(n,k) ≤ |I| times the global nonnegative count. Here |I| = n(k−1)² and d = k(k−1)², so the required fraction is exactly k/n [#966069]. Equal underlying sets retain their multiplicities.

## Attempts and obstacles
The nested proof [#966067] uses a different count. Too few good indices give a long cyclic interval and forward and reverse prefix-sum constraints [#966064]. In each direction A and B meet every sign pair modulo k. Removing at most k²/10000 pairs from A × B still leaves at least 3k/5 distinct sums [#966063]. The error allowance uses the ambient k², and the sumset counts residues only once. No failed attempts were listed and no independent Lean build was run.
