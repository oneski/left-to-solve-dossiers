# Odd-degree characters of the Sylow 2-subgroup Sym_n(2) ⋊ U_n(2)

**Left to Solve ID** `arxiv-2010.14837`

The section "Action of Galois automorphisms in the local case" of arXiv:2010.14837 uses the group `R ≅ Sym_n(2) ⋊ U_n(2)`, where `U_n(2)` acts on symmetric matrices over `𝔽₂` by `x · s = x s xᵀ`. This group is a Sylow 2-subgroup in the relevant symplectic-type setting. The statement proves two things for `n ≥ 2`. The abelianization of `R` is `(ℤ/2)^{n+1}`. Every odd-degree irreducible complex representation of `R` is linear, and it is fixed by every Galois automorphism `σ`, with the exact form of the fixing condition in the pinned statement.
[Wiki problem](https://wiki.lefttosolve.com/problem/arxiv-2010.14837) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/7fb0f6d227202f1c09580199866a508570c2cd4b/statements/arxiv-2010.14837.lean#L213-L223) · [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/7fb0f6d227202f1c09580199866a508570c2cd4b/proofs/arxiv-2010.14837.lean#L1100-L1165)

## Reduction and accepted work

There is no reduction file. The root `OMA.S_arxiv_2010_14837.main` [#3162098] is solved by `OMA.solution` [#3162387]. The proof uses `rGroup_isPGroup` together with `odd_irrep_finrank_one`: an irreducible representation of a 2-group of odd dimension has dimension 1. The problem has 24 declarations.

## Remaining Lean goal

There is no open leaf. The frontier reports `openNeeded 0` and `settled true`. `RGroup n` carries an explicit group instance `rGroupInstance n` built from the semidirect product.

## Proof lead

The local statement is closed. Linear characters of a 2-group take values `±1` on its abelianization `(ℤ/2)^{n+1}`, so Galois invariance follows. That makes the second part essentially formal once the first holds. The paper's global McKay–Navarro-type statements about the action of Galois automorphisms are not formalized. The next formal target would be the Galois-equivariant bijection between odd-degree characters of the ambient group and of `N(R)`.

## Verification

Checked 2026-12-24 against wiki index commit `7fb0f6d227202f1c09580199866a508570c2cd4b` (nearest `/api/info` snapshot, built 2026-12-25T02:44:12.340Z). Evidence: `/api/brief/arxiv-2010.14837`, `/api/problem/arxiv-2010.14837` (files: `statements/arxiv-2010.14837.lean`, `proofs/arxiv-2010.14837.lean`; 24 declarations; progress open 0, solved 1, closed true), `/api/frontier/arxiv-2010.14837` (openNeeded 0, settled true, disproved false), and declaration records `/api/decl/3162098`, `/api/decl/3162387`. Declaration URLs are pinned at `7fb0f6d227202f1c09580199866a508570c2cd4b`. `GET /api/dossier/arxiv-2010.14837` returned HTTP 404. Upstream `main` was not fetched. No Lean compilation and no `oma.sh check` were run. This file is a local draft only.
