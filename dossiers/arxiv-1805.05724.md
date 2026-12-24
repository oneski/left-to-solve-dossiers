# Flor’s decomposition theorem for non-negative real idempotent matrices

**Left to Solve ID** `arxiv-1805.05724`

If `I` is an `n × n` real matrix with non-negative entries, `I² = I`, and rank `k`, then a simultaneous permutation of rows and columns puts `I` in the block form `[[0, A J, A J B], [0, J, J B], [0, 0, 0]]`, where `J` is block-diagonal with `k` non-negative rank-1 idempotent blocks and `A`, `B` are non-negative.

[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/3d785b59e5a4c47d7367f0f2351f300bf340549e/statements/arxiv-1805.05724.lean#L37-L70) · [Wiki problem](https://wiki.lefttosolve.com/problem/arxiv-1805.05724) · [Wiki declaration](https://wiki.lefttosolve.com/api/decl/3109754)

## Reduction and accepted work

Indexed files: `statements/arxiv-1805.05724.lean`, `proofs/arxiv-1805.05724.lean`. No reduction. Frontier: `openNeeded=0`, `settled=True`. The module documentation cites Zimmermann, arXiv:1805.05724, Theorem Flor, and notes that the paper’s 2-representation results are not formalized.

`OMA.solution` [#3108166] is proved in a long file.

## Remaining Lean goal

No open leaf remains. `OMA.S_arxiv_1805_05724.main` [#3109754] is indexed `solved`. The existential produces `p+q+r = n`, block sizes `s c > 0` summing to `q`, rank-1 idempotent blocks `Jblk c`, non-negative `A` and `B`, and a permutation `σ`. The brief truncates the signature at `let P`; the pinned statement continues with the conjugated block identity.

## Proof lead

The root is already proved. Reuse should keep entrywise non-negativity; the theorem is not claimed for arbitrary real idempotents. This draft did not recompile the proof.

## Verification

Checked 2026-12-23 against wiki index `f7239b762482fd2a64e09494420a69cd03eea23d` (built `2026-12-24T02:52:21.687Z`). Upstream commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. Declaration URLs pointed at blob `3d785b59e5a4c47d7367f0f2351f300bf340549e`. Indexed files: `statements/arxiv-1805.05724.lean`, `proofs/arxiv-1805.05724.lean`. `GET /api/dossier/arxiv-1805.05724` returned HTTP 404. Failure reports: 0. No Lean compilation and no `oma.sh check`. This file is a local draft only.
