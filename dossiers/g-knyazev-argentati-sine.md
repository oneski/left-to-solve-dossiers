# Ritz value changes bounded by sines of angles times the spectral spread

**Left to Solve ID** `g-knyazev-argentati-sine`

Let `A` be a `d × d` Hermitian matrix and `X, Y` two orthonormal `d × k` frames with principal angles `θ₁ ≥ ⋯ ≥ θ_k`. Knyazev and Argentati (SIAM J. Matrix Anal. Appl. 31, 2010) conjectured weak majorization of the Ritz-value differences `|λ_i(XᴴAX) − λ_i(YᴴAY)|` by `s_j sin θ_j`, where `s_j = λ_j(A) − λ_{d−j+1}(A)` is the spectral spread. Massey, Stojanoff and Zárate (arXiv:2012.09018) proved the bound with `θ_j` in place of `sin θ_j`.
[Wiki problem](https://wiki.lefttosolve.com/problem/g-knyazev-argentati-sine) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/c0e3ec23f8e58645c65641185b037a5eb204880c/statements/g-knyazev-argentati-sine.lean#L51-L57)

## Reduction and accepted work

There is no reduction file and no proof file. The root `OMA.S_g_knyazev_argentati_sine.main` [#3409263] is open, with four definitions: `topSum`, `eigs`, `spread` and `sines`.

## Remaining Lean goal

The open leaf is `g-knyazev-argentati-sine`, declaration [#3409263]. For each `m ≤ k`, the sum of the `m` largest entries of `|eigs(XᴴAX)_i − eigs(YᴴAY)_i|` is at most `∑_{j<m} spread A (j+1) · sines X Y j`. The `sines` are read from the eigenvalues of `(XᴴY)ᴴ(XᴴY)`, and the Hermitian proofs `hX`, `hY` and `hM` are explicit arguments. Before working on the proof, check two things: the eigenvalue ordering used by `eigs` and `sines` (descending or ascending), and whether `sines` returns `sin θ` or `cos θ`. The inequality is only correct with matching orderings.

## Proof lead

The conjecture is open. Known partial results are the `θ_j` version (Massey–Stojanoff–Zárate) and the case `m = 1` with `sin θ_max`, which goes back to Knyazev–Argentati. A formal first step is the case `k = 1`, where the claim reads `|xᴴAx − yᴴAy| ≤ (λ_max − λ_min) sin θ` for unit vectors. This is classical and provable by a 2-dimensional reduction to the span of `x` and `y`. Unverified: the general case might follow from the MSZ proof with `sin` in place of `θ` if their "spectral spread majorization" lemma is applied to `XᴴY` directly, but MSZ say the `sin` version is not implied by their method.

## Verification

Checked 2026-12-24 against wiki index commit `c0e3ec23f8e58645c65641185b037a5eb204880c` (`/api/info`, built 2026-12-25T02:05:55.495Z). Evidence: `/api/brief/g-knyazev-argentati-sine`, `/api/problem/g-knyazev-argentati-sine` (files: `statements/g-knyazev-argentati-sine.lean`; 5 declarations; progress open 1, solved 0, closed false), `/api/frontier/g-knyazev-argentati-sine` (openNeeded 1, settled false, disproved false), and declaration records `/api/decl/3409263`. Declaration URLs are pinned at `c0e3ec23f8e58645c65641185b037a5eb204880c`. `GET /api/dossier/g-knyazev-argentati-sine` returned HTTP 404. Upstream `main` was not fetched. No Lean compilation and no `oma.sh check` were run. This file is a local draft only.
