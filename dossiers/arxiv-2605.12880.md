# Schur positivity of ribbon Kazhdan–Lusztig immanants

**Left to Solve ID** `arxiv-2605.12880`

Construct the required R and Kazhdan–Lusztig polynomial families and prove Schur positivity for every encoded ribbon decomposition. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/statements/arxiv-2605.12880.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2605.12880)

## Reduction and accepted work

The checked wiki record lists only `statements/arxiv-2605.12880.lean`, with one public open root theorem and no accepted reductions or proof files. The useful route is therefore the root itself; no intermediate hypothesis is being treated as proved.

## Remaining Lean goal

Open leaf: `arxiv-2605.12880`, declaration [`OMA.S_arxiv_2605_12880.main`](https://wiki.lefttosolve.com/api/decl/1035243). The root uses definitions in the same problem namespace, including [`OMA.S_arxiv_2605_12880.Cell`](https://wiki.lefttosolve.com/api/decl/1035225), [`OMA.S_arxiv_2605_12880.Perm`](https://wiki.lefttosolve.com/api/decl/1035226), [`OMA.S_arxiv_2605_12880.PolynomialFamily`](https://wiki.lefttosolve.com/api/decl/1035227), [`OMA.S_arxiv_2605_12880.content`](https://wiki.lefttosolve.com/api/decl/1035228).

```lean
∀ n : ℕ, ∃ R K : PolynomialFamily n, RPolynomials R ∧ KLPolynomials R K ∧ ∀ (box : ℤ → Cell), InfiniteRibbon box → ∀ (outer inner : YoungDiagram), inner ≤ outer → ∀ copies lower upper : Fin n → ℤ, RibbonDecomposition box (diagramCells outer \ diagramCells inner) copies lower upper → ∀ v : Perm n, SchurPositive (fun alphabetSize => immanant K v (fun i j => ribbonEntry box (lower j) (upper i) alphabetSize))
```

The requested conclusion and its scope are summarized above and in the proof lead below. No reuse proof is proposed as verified; no downloaded `OMA.solution` was compared or passed through `oma.sh check`.

## Proof lead

Separate existence of polynomial families satisfying their recurrences from positivity of the immanants built from ribbon Schur entries. Seek a tableau or nonintersecting-path expansion whose weights match the immanant coefficients. The proof must use the specific lower/upper indexing and give Schur expansions uniformly in alphabet size, not merely nonnegative monomial coefficients. This is an unverified research lead. No new computation or Lean check was performed for this dossier.

## Verification

Checked 2026-12-07 against wiki index `11f4e7370d10c88084285a0edf6fa6345e013807`. The problem record reports the root open and the wiki dossier endpoint reports no existing dossier; the repository path was also absent before installation. The complete pinned upstream proof tree at `480c335ac5c68105c151e2b5664104e475baa8d5` was checked for the exact root and leaf path `proofs/arxiv-2605.12880.lean` (the same path here), which is absent. Evidence for the goal and local definitions is the linked indexed declaration record and pinned statement; no full-source proof audit is claimed. Pending submissions and desk availability were not checked.
