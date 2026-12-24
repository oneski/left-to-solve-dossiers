# Independence of five effective surfaces on the toroidal compactification of A₃

**Left to Solve ID** `arxiv-2007.02995`

Grushevsky–Hulek record the intersection numbers of five effective surfaces on the perfect-cone compactification of `A₃` against the basis `L², LM, M², β₂` of `H⁴`. The formal statement takes those five vectors as input and proves that none is a non-negative real linear combination of the other four.

[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/f7239b762482fd2a64e09494420a69cd03eea23d/statements/arxiv-2007.02995.lean#L40-L42) · [Wiki problem](https://wiki.lefttosolve.com/problem/arxiv-2007.02995) · [Wiki declaration](https://wiki.lefttosolve.com/api/decl/3188478)

## Reduction and accepted work

Indexed files: `statements/arxiv-2007.02995.lean`, `proofs/arxiv-2007.02995.lean`. No reduction. Frontier: `openNeeded=0`, `settled=True`. The module documentation says the intersection table is taken as input, as in the paper’s own proof of Corollary cor:indep.

`OMA.solution` [#3186653] is proved.

## Remaining Lean goal

No open leaf remains. `OMA.S_arxiv_2007_02995.main` [#3188478] is indexed `solved`:

```lean
∀ i : Fin 5, ¬ ∃ c : Fin 5 → ℝ, (∀ j, 0 ≤ c j) ∧ c i = 0 ∧ v i = ∑ j, c j • v j
```

Here `v i` is the intersection vector of the `i`-th surface.

## Proof lead

The root is already proved by linear algebra on the five explicit vectors. The geometric identification of those vectors with intersection numbers on the compactification is not a Lean goal on this record. This draft did not recompile the proof.

## Verification

Checked 2026-12-23 against wiki index `f7239b762482fd2a64e09494420a69cd03eea23d` (built `2026-12-24T02:52:21.687Z`). Upstream commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. Indexed files: `statements/arxiv-2007.02995.lean`, `proofs/arxiv-2007.02995.lean`. `GET /api/dossier/arxiv-2007.02995` returned HTTP 404. Failure reports: 0. No Lean compilation and no `oma.sh check`. This file is a local draft only.
