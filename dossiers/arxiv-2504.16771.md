# Projective variety recovery from unknown linear projections

**Left to Solve ID** `arxiv-2504.16771`

Lemma `lemma::Fn-1` of arXiv:2504.16771 identifies the centre of a linear projection `ℙⁿ → ℙⁿ⁻¹`, the second epipole, and the linear relation between the two images of a point. The indexed Lean statement is that matrix computation.

[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/165b91ca67fac19a4a8192970c67f941269b8333/statements/arxiv-2504.16771.lean#L33-L42) · [Wiki problem](https://wiki.lefttosolve.com/problem/arxiv-2504.16771)

## Reduction and accepted work

The wiki index lists `statements/arxiv-2504.16771.lean` and `proofs/arxiv-2504.16771.lean`. There is no reduction file. Progress is open 0, solved 1, closed true.

The module documentation writes each projection matrix as `[A_i, m_i]` with `A_i` invertible. A point of `ℙⁿ` is a pair `(x, t)`. The centre of the first projection is `O₁ = (−A₁⁻¹ m₁, 1)`. The second epipole is `e₂ = −A₂ A₁⁻¹ m₁ + m₂`. For every point `Q = (x, t)`, the images satisfy `p₂ = H p₁ + t e₂` with `H = A₂ A₁⁻¹`. The exterior-product packaging of the paper is replaced by this explicit linear relation.

`OMA.solution` [#3189715] is indexed `proved`. The opening of the proof checks `A₁ O₁ = 0` by inverting `A₁`.

The frontier cheapest path is `via=[]` with `openNeeded=0`, `ready=0`, `settled=True`. No open leaf remains.

The wiki declaration URLs for this problem are pinned to commit `165b91ca67fac19a4a8192970c67f941269b8333`.

## Remaining Lean goal

The indexed root is closed. `OMA.S_arxiv_2504_16771.main` [#3188483] is indexed `solved`. The conclusion is the four-fold matrix identity described above. The full signature is the pinned declaration linked above. `OMA.solution` [#3189715] is the accepted proof. No open Lean leaf remains.

## Proof lead

No remaining proof obligation is indexed. A reuse check should recompile `proofs/arxiv-2504.16771.lean` and confirm that the linear relation `p₂ = H p₁ + t e₂` is the form from which the paper reads the fundamental-matrix identity. This draft did not recompile the proof.

## Verification

Checked 2026-12-23. Wiki `/api/info` index commit `f7239b762482fd2a64e09494420a69cd03eea23d`, index build `2026-12-24T02:52:21.687Z`. Declaration URLs returned by the wiki for this problem are pinned to `165b91ca67fac19a4a8192970c67f941269b8333`. Evidence used: brief, problem, frontier, dossier HTTP 404, failures HTTP 200 with 0 reports, and pinned declaration records for the statement and `OMA.solution`. Indexed files: `statements/arxiv-2504.16771.lean`, `proofs/arxiv-2504.16771.lean`. Full upstream `main` sources were not downloaded independently of the wiki declaration bodies. No Lean compilation and no `oma.sh check` were performed. This file is a local draft only.
