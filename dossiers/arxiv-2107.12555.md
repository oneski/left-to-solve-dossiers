# Iwasawa theory for p-torsion class group schemes in characteristic p

**Left to Solve ID** `arxiv-2107.12555`

Booher and Cais compute explicit ramification and genus formulae for a basic `ℤ_p`-tower over the projective line, and an `a`-number formula for a basic `ℤ₂`-tower. The indexed Lean statement proves those formulae from the geometric inputs taken as hypotheses.

[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/165b91ca67fac19a4a8192970c67f941269b8333/statements/arxiv-2107.12555.lean#L38-L55) · [Wiki problem](https://wiki.lefttosolve.com/problem/arxiv-2107.12555)

## Reduction and accepted work

The wiki index lists `statements/arxiv-2107.12555.lean` and `proofs/arxiv-2107.12555.lean`. There is no reduction file. Progress is open 0, solved 1, closed true.

The module documentation cites Lemma `lem:basicinvariants` and Corollary `cor:anumberbasic`. The upper breaks `s(n) = d p^{n−1}`, the lower-break formula, Riemann–Hurwitz with one branch point, and `g(0) = 0` are hypotheses. The conclusions are the cleared formulae for the lower break and the genus. The second part is the `a`-number formula for odd ramification invariant `d` and `p = 2`. Geometric facts themselves are not derived. Monodromy stability and the paper’s conjectures for `p > 2` are left out.

`OMA.solution` [#3138629] is indexed `proved`. Its body is the pair of `part1` and `part2`.

The frontier cheapest path is `via=[]` with `openNeeded=0`, `ready=0`, `settled=True`. No open leaf remains.

The wiki declaration URLs for this problem are pinned to commit `165b91ca67fac19a4a8192970c67f941269b8333`.

## Remaining Lean goal

The indexed root is closed. `OMA.S_arxiv_2107_12555.main` [#3141381] is indexed `solved`. The first conjunct is the ramification and genus computation; the second is the `a`-number formula. The full signature is the pinned declaration linked above. `OMA.solution` [#3138629] is the accepted proof. No open Lean leaf remains.

## Proof lead

No remaining proof obligation is indexed. A reuse check should recompile `proofs/arxiv-2107.12555.lean` and confirm that the geometric inputs remain hypotheses, matching the module documentation. This draft did not recompile the proof.

## Verification

Checked 2026-12-23. Wiki `/api/info` index commit `f7239b762482fd2a64e09494420a69cd03eea23d`, index build `2026-12-24T02:52:21.687Z`. Declaration URLs returned by the wiki for this problem are pinned to `165b91ca67fac19a4a8192970c67f941269b8333`. Evidence used: brief, problem, frontier, dossier HTTP 404, failures HTTP 200 with 0 reports, and pinned declaration records for the statement and `OMA.solution`. Indexed files: `statements/arxiv-2107.12555.lean`, `proofs/arxiv-2107.12555.lean`. Full upstream `main` sources were not downloaded independently of the wiki declaration bodies. No Lean compilation and no `oma.sh check` were performed. This file is a local draft only.
