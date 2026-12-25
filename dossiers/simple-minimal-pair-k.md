# Two non-K-trivial sequences that take turns being K-trivial

**Left to Solve ID** `simple-minimal-pair-k`

The question is from arXiv:2611.38265. Let `K` be prefix-free Kolmogorov complexity and `x|n` the first `n` bits of `x`. Are there sequences `x` and `y` and a constant `c` with the following two properties? For every `n`, at least one of `K(x|n) ≤ K(n) + c` and `K(y|n) ≤ K(n) + c` holds. And neither `x` nor `y` is K-trivial on its own. The wiki statement asserts yes for every universal prefix-free `K`. The problem is **open**, with no proof attempts recorded on the wiki.
[Wiki problem](https://wiki.lefttosolve.com/problem/simple-minimal-pair-k) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/26deebcc0038f035ba0376359450fa83436b683e/statements/simple-minimal-pair-k.lean#L55-L59) · [Source](https://arxiv.org/abs/2611.38265)

## Reduction and accepted work

There is no reduction and no proof file. The root `OMA.S_simple_minimal_pair_k.main` [#3426004] is the only hypothesis.

## Remaining Lean goal

Open leaf: **`simple-minimal-pair-k`**, declaration `OMA.S_simple_minimal_pair_k.main` [#3426004]:

`∀ K, IsUniversalK K → ∃ x y c, (∀ n, K (initSeg x n) ≤ K (binary n) + c ∨ K (initSeg y n) ≤ K (binary n) + c) ∧ ¬ IsSimple K x ∧ ¬ IsSimple K y`.

The definitions:
- `IsUniversalK` [#3426000] says `K = K_f` for a prefix-free partial computable `f` (`IsMachine` [#3425998], `KM` [#3425999]) that dominates every machine up to an additive constant.
- `IsSimple K x` [#3426003] is K-triviality: `∃ c, ∀ n, K(x|n) ≤ K(n) + c`.
- `binary` [#3426001] is least-significant-bit first.

As the module doc notes, the property does not depend on the choice of universal `K`.

## Proof lead

Facts to use, from the K-triviality literature and recalled without re-checking: K-trivial sequences are `Δ⁰₂`, there are only countably many, and they form an ideal in the Turing degrees. A positive construction must make `x` and `y` alternate between long stretches of "simple at every length" and stretches where they are not. The difficulty is that `K(x|n) ≤ K(n) + c` constrains the whole prefix, not just the recent bits.

One heuristic, unverified: encode the information of `x`'s complex blocks into the lengths themselves. Choose lengths `n_i` whose shortest descriptions determine `x|n_i`, so that `x` is simple at those lengths while `y` covers the remaining lengths. The gap between isolated lengths and whole intervals of lengths is the main obstacle.

A negative answer would need a "pairing" lemma: if `x` and `y` jointly cover all lengths with constant `c`, then one of them is K-trivial. A natural attempt combines the coding theorem with the counting bound of Chaitin's theorem, which allows only `O(2^c)` sequences that are `c`-simple at every length.

## Verification

Checked 2026-12-25 against wiki index commit `26deebcc0038f035ba0376359450fa83436b683e` (`/api/info` snapshots before and after the evidence fetch, built 2026-12-25T03:47:22.294Z). Evidence: `/api/brief/simple-minimal-pair-k`, `/api/problem/simple-minimal-pair-k` (files: `statements/simple-minimal-pair-k.lean`; 7 declarations; progress open 1, solved 0, closed false), `/api/frontier/simple-minimal-pair-k` (openNeeded 1, settled false, disproved false), and declaration records `/api/decl/3426004`. Declaration URLs are pinned at `26deebcc0038f035ba0376359450fa83436b683e`. `GET /api/dossier/simple-minimal-pair-k` returned HTTP 404. Upstream `main` was not fetched. No Lean compilation and no `oma.sh check` were run. This file is a local draft only.
