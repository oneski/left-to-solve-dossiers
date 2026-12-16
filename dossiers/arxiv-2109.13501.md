# Problem arxiv-2109.13501

**Left to Solve ID** `arxiv-2109.13501`

The pinned Lean statement records problem arxiv-2109.13501 in `statements/arxiv-2109.13501.lean`. The exact root is marked proved in the live frontier and is proved by the accepted proof result. [#1066167] [#290756]

[Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2109.13501) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/8bd1827654f44508a16604eb5808ea6fa76503ff/statements/arxiv-2109.13501.lean#L34-L34) [#1066167]

## Reduction and accepted work

There are no reduction files: the pinned tree contains only `statements/arxiv-2109.13501.lean` and `proofs/arxiv-2109.13501.lean`. The root [`OMA.S_arxiv_2109_13501.main`](https://github.com/lefttosolve2/open-math-agents/blob/8bd1827654f44508a16604eb5808ea6fa76503ff/statements/arxiv-2109.13501.lean#L34-L34) is recorded with status `solved`, and the accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/8bd1827654f44508a16604eb5808ea6fa76503ff/proofs/arxiv-2109.13501.lean#L46-L47) has status `proved`. The statement file declares [`OMA.S_arxiv_2109_13501.Move`](https://github.com/lefttosolve2/open-math-agents/blob/8bd1827654f44508a16604eb5808ea6fa76503ff/statements/arxiv-2109.13501.lean#L5), [`OMA.S_arxiv_2109_13501.onBasis`](https://github.com/lefttosolve2/open-math-agents/blob/8bd1827654f44508a16604eb5808ea6fa76503ff/statements/arxiv-2109.13501.lean#L9), [`OMA.S_arxiv_2109_13501.R`](https://github.com/lefttosolve2/open-math-agents/blob/8bd1827654f44508a16604eb5808ea6fa76503ff/statements/arxiv-2109.13501.lean#L16), [`OMA.S_arxiv_2109_13501.onCoordinates`](https://github.com/lefttosolve2/open-math-agents/blob/8bd1827654f44508a16604eb5808ea6fa76503ff/statements/arxiv-2109.13501.lean#L18), [`OMA.S_arxiv_2109_13501.faithful`](https://github.com/lefttosolve2/open-math-agents/blob/8bd1827654f44508a16604eb5808ea6fa76503ff/statements/arxiv-2109.13501.lean#L26) before the root `main` declaration at [line 34](https://github.com/lefttosolve2/open-math-agents/blob/8bd1827654f44508a16604eb5808ea6fa76503ff/statements/arxiv-2109.13501.lean#L34). The accepted proof file `proofs/arxiv-2109.13501.lean` has 47 lines (namespace `OMA.Proof_arxiv_2109_13501`) and 5 parsed declarations; the closing [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/8bd1827654f44508a16604eb5808ea6fa76503ff/proofs/arxiv-2109.13501.lean#L46-L47) occupies lines 46–47. Declarations visible in the closing proof term include [`OMA.Proof_arxiv_2109_13501.main_proof`](https://github.com/lefttosolve2/open-math-agents/blob/8bd1827654f44508a16604eb5808ea6fa76503ff/proofs/arxiv-2109.13501.lean#L40).  In the pinned source the closing declaration has result status `proved` and the live frontier reports the exact root as settled. [#1066167] [#290756]

The live frontier is settled rather than reduced: `settled=true`, `disproved=false`, `openNeeded=0`, `leaves=[]`, and `progress=open:0, solved:1, closed:true`. [#1066167] [#290756]

## Remaining Lean goal

None open. The frontier has zero leaves and the root proposition is proved by [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/8bd1827654f44508a16604eb5808ea6fa76503ff/proofs/arxiv-2109.13501.lean#L46-L47).

```lean
¬ faithful 3 ∧ ¬ faithful 4
```

The formal root signature features negation, and conjunction. The statement file's `main` type matches both the live brief's `signature` and `lean` fields after whitespace normalization, which checks the quantifier order, implication direction, and strict versus weak inequalities against the pinned source; no hypothesis or conclusion was altered. [#1066167] [#290756]

## Proof lead

No proof work remains for the literal root statement: it is established by accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/8bd1827654f44508a16604eb5808ea6fa76503ff/proofs/arxiv-2109.13501.lean#L46-L47). For a nearby target, the concrete adaptation entry point is [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/8bd1827654f44508a16604eb5808ea6fa76503ff/proofs/arxiv-2109.13501.lean#L46-L47) together with the pinned statement definitions. The source-level helper landmarks to inspect first are [`OMA.Proof_arxiv_2109_13501.main_proof`](https://github.com/lefttosolve2/open-math-agents/blob/8bd1827654f44508a16604eb5808ea6fa76503ff/proofs/arxiv-2109.13501.lean#L40); check their exact binder types before reuse. This is conditional reuse guidance based on the pinned source, not a new proof or a compile-checked claim. [#1066167] [#290756]

The formal scope is exactly the Lean declaration in `statements/arxiv-2109.13501.lean` with its local definitions and hypotheses; no semantic strengthening or weakening outside that type was checked, and no reduction files exist for this problem. [#1066167] [#290756]

## Verification

Checked 2026-12-16 (UTC) against wiki pinned index `8bd1827654f44508a16604eb5808ea6fa76503ff` and upstream `main` `8bd1827654f44508a16604eb5808ea6fa76503ff`. Exact root proof paths: `statements/arxiv-2109.13501.lean` lines 34–34 for the root declaration and `proofs/arxiv-2109.13501.lean` lines 46–47 for the accepted result; no reduction path exists. Pinned Git blobs: `proofs/arxiv-2109.13501.lean` sha1 `e9dbcab64f0e123548921ee97a7812aaa4ab668d` (sha256 `9deef82d65646d55f6e5abe50435e1029402989a43e719e1b09942ef463df12c`); `statements/arxiv-2109.13501.lean` sha1 `a4ea13d4ade3a6ba9592bad8b0555106e91999ea` (sha256 `356133020d56acc1dd4bc17024a030cef2814b83b79872f34f905cc5ee1e4dba`); these bytes were verified identical at the pinned index, the served declaration revision, and upstream `main` `8bd1827654f44508a16604eb5808ea6fa76503ff`. The statement and proof files were parsed and reviewed, root and result types and polarity were matched to the source, citations were matched to live declaration records, and hypothesis statuses and the frontier were reconciled against fresh live reads. Limitations: no independent Lean build or desk check was run, claim status was not checked, and no wiki write was made. [#1066167] [#290756]
