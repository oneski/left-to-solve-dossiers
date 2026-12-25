# Chern classes and selection rules for hypersurfaces M_6^k in ℂℙ^5

**Left to Solve ID** `arxiv-2509.24357`

arXiv:2509.24357 studies elliptic Gromov–Witten-type invariants of degree-`k` hypersurfaces `M_6^k ⊂ ℂℙ⁵`. The indexed statement formalizes the polynomial identities and arithmetic consequences:
- the total Chern class `c(M_N^k) = (1 + h)^N/(1 + kh)`, truncated, and its uniqueness;
- the coefficients `c₀, …, c₄` for `N = 6` and the `g = 1`, `d = 0` invariant `−(1/24)·k·c₃(6, k)`;
- the dimension selection rule: for `g = 1`, `d ≥ 1` there are no insertions when `k > 6` and only the empty insertion when `k = 6`, and for `g = 0` only `O_{h²}`;
- the degree-1 coefficient `−(k² − 5k + 9)/24`, which is negative for all integers `k`.

It is **proved**.
[Wiki problem](https://wiki.lefttosolve.com/problem/arxiv-2509.24357) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/26deebcc0038f035ba0376359450fa83436b683e/statements/arxiv-2509.24357.lean#L81-L81) · [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/26deebcc0038f035ba0376359450fa83436b683e/proofs/arxiv-2509.24357.lean#L41-L93)

## Reduction and accepted work

There is no reduction file. The root `OMA.S_arxiv_2509_24357.main` [#3373738] states `MainClaim`, and is solved by `OMA.solution` [#3378478]. Existence of the truncated Chern polynomial follows from the recursion of `chernCoeff` [#3373734] through `Polynomial.X_pow_dvd_iff`. Uniqueness compares coefficients by induction. The `N = 6` values and the selection rule close by `ring`, `omega` and `decide`-style arguments. The degree-1 sign follows because `k² − 5k + 9` has negative discriminant.

## Remaining Lean goal

There is no open leaf. The objects:
- `chernPoly N k d = Σ_{j ≤ d} c_j X^j` [#3373735] with `c_j = Σ_{i ≤ j} (−k)^i C(N, j − i)`, characterized by `X^{d+1} ∣ (1 + kX)·chernPoly − (1 + X)^N` in `ℤ[X]`.
- The selection rule is `Σ_a m_a(a − 1) = d(6 − k)` (plus 1 for `g = 0`) over insertion counts `(m₂, m₃, m₄)`.
- `deg1Coeff` [#3373736] is the stated rational coefficient.

The module doc lists what is not stated: the main enumerative conjecture, Gromov–Witten axioms and the counting of elliptic curves.

## Proof lead

The arithmetic is complete. The paper's main object is a conjecture on counts `E_{d,a,b,c}` of elliptic curves in `M_6^k`. That needs Gromov–Witten theory, far from Mathlib. Nearby checkable steps:
1. **The genus-0 degree-1 count.** The selection rule forces `(a, b, c) = (1, 0, 0)`, the invariant `⟨O_{h²}⟩_{0,1}` that counts lines on the hypersurface. For `k = 6`, the number of lines on a general sextic fourfold through a fixed codimension condition is computable by Schubert calculus on `Gr(2, 6)`. A formal Schubert-calculus statement, the top Chern class of `Sym^6` of the dual tautological bundle restricted appropriately, is a finite computation in a cohomology ring. It could be encoded as a polynomial identity like `chernPoly`.
2. **The Euler characteristic.** Record `χ(M_6^k) = k · c₄(6, k)`, with the integral `∫h⁴ = k` as a stated normalization. For the Calabi–Yau sextic, `k = 6`, this gives `6 · 435 = 2610`, the classical value. It is a one-line consequence of the `c₄` clause and ties the polynomial identities to a known invariant.

## Verification

Checked 2026-12-25 against wiki index commit `26deebcc0038f035ba0376359450fa83436b683e` (`/api/info` snapshots before and after the evidence fetch, built 2026-12-25T04:07:04.980Z). Evidence: `/api/brief/arxiv-2509.24357`, `/api/problem/arxiv-2509.24357` (files: `statements/arxiv-2509.24357.lean`, `proofs/arxiv-2509.24357.lean`; 11 declarations; progress open 0, solved 1, closed true), `/api/frontier/arxiv-2509.24357` (openNeeded 0, settled true, disproved false), and declaration records `/api/decl/3373738`, `/api/decl/3378478`. Declaration URLs are pinned at `26deebcc0038f035ba0376359450fa83436b683e`. `GET /api/dossier/arxiv-2509.24357` returned HTTP 404. Upstream `main` was not fetched. No Lean compilation and no `oma.sh check` were run. This file is a local draft only.
