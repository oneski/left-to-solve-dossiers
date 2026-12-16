# The boundary conjecture for doubly stochastic spectra

**Left to Solve ID** `arxiv-1908.03647`

Each boundary eigenvalue occurs on a closed segment joining permutation matrices. The endpoints include the case of a single permutation matrix. The exact root is recorded as open in the live frontier; the root proposition remains open by the recorded reduction tree and proof statuses described below. [#1063695] [#1302751]

[Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-1908.03647) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/2ab7933c56a7533e40ddb30a3667d4ec2b3d01ff/statements/arxiv-1908.03647.lean#L22-L26) [#1063695]

## Reduction and accepted work

The pinned tree contains `statements/arxiv-1908.03647.lean` with 1 reduction file(s) and 1 proof-tree file(s). The root [`OMA.S_arxiv_1908_03647.main`](https://github.com/lefttosolve2/open-math-agents/blob/2ab7933c56a7533e40ddb30a3667d4ec2b3d01ff/statements/arxiv-1908.03647.lean#L22-L26) has live status `open`; The statement file declares [`OMA.S_arxiv_1908_03647.complexSpectrum`](https://github.com/lefttosolve2/open-math-agents/blob/2ab7933c56a7533e40ddb30a3667d4ec2b3d01ff/statements/arxiv-1908.03647.lean#L13) (“The eigenvalues over the complex numbers of a real square matrix.”), [`OMA.S_arxiv_1908_03647.eigenvalueRegion`](https://github.com/lefttosolve2/open-math-agents/blob/2ab7933c56a7533e40ddb30a3667d4ec2b3d01ff/statements/arxiv-1908.03647.lean#L17) (“The region DSₙ of eigenvalues attained by doubly stochastic matrices.”) before the root `main` declaration at [line 22](https://github.com/lefttosolve2/open-math-agents/blob/2ab7933c56a7533e40ddb30a3667d4ec2b3d01ff/statements/arxiv-1908.03647.lean#L22). Reduction file `reductions/arxiv-1908.03647.R1.lean` (127 lines, 9 parsed declarations) is registered as [`OMA.R_arxiv_1908_03647_R1.main`](https://github.com/lefttosolve2/open-math-agents/blob/2ab7933c56a7533e40ddb30a3667d4ec2b3d01ff/reductions/arxiv-1908.03647.R1.lean#L113-L125) (id [#1302751], status `proved`). Its derivation premises are [`OMA.R_arxiv_1908_03647_R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/2ab7933c56a7533e40ddb30a3667d4ec2b3d01ff/reductions/arxiv-1908.03647.R1.lean#L99-L102) (id [#1302749], status `open`), [`OMA.R_arxiv_1908_03647_R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/2ab7933c56a7533e40ddb30a3667d4ec2b3d01ff/reductions/arxiv-1908.03647.R1.lean#L95-L95) (id [#1302748], status `solved`). Its `main` declaration has source type `H1 → H2 → type_of% @OMA.S_arxiv_1908_03647.main`. Proof-tree files: `proofs/arxiv-1908.03647.R1.H1.lean` (45 lines, auxiliary hypothesis proof file).  [#1063695] [#1302751]

The live frontier reports `settled=false`, `reduced=true`, `disproved=false`, `openNeeded=1`, `1` frontier leaf/leaves, and `progress=open:2, solved:1, closed:false`. A reduction node derives its target from hypotheses and never proves the target by itself. [#1063695] [#1302751]

## Remaining Lean goal

The live frontier is open and reduced: `settled=false`, `reduced=true`, `openNeeded=1`, `progress=open:2, solved:1, closed:false`. The root itself is recorded open; no accepted solution result exists, so the reductions only derive the root from hypotheses. The remaining frontier leaves are:

- Leaf node `arxiv-1908.03647.R1.H2` is declaration [`OMA.R_arxiv_1908_03647_R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/2ab7933c56a7533e40ddb30a3667d4ec2b3d01ff/reductions/arxiv-1908.03647.R1.lean#L99-L102) (id [#1302749]) in `reductions/arxiv-1908.03647.R1.lean`, status `open`, `ready=false`. Source doc: “Strictly subunit boundary eigenvalues have an eigenvector whose permuted coordinates contain a collinear family spanning its scalar multiple by convexity.”.

  ```lean
  ∀ n : ℕ, 0 < n → ∀ z ∈ frontier (eigenvalueRegion n), ‖z‖ < 1 → ∃ (v : Fin n → ℂ) (S : Finset (Equiv.Perm (Fin n))), v ≠ 0 ∧ S.Nonempty ∧ Collinear ℝ (Set.range fun p : S => v ∘ p.val) ∧ z • v ∈ convexHull ℝ (Set.range fun p : S => v ∘ p.val)
  ```

These open declarations are not usable facts; none is proved by the partial reduction tree.


```lean
∀ n : ℕ, 0 < n → ∀ z ∈ frontier (eigenvalueRegion n),
      ∃ (P Q : Equiv.Perm (Fin n)) (t : ℝ), t ∈ Set.Icc 0 1 ∧
        z ∈ complexSpectrum (t • P.permMatrix ℝ + (1 - t) • Q.permMatrix ℝ)
```

The formal root signature features universal quantification, existential quantification, implication, conjunction, and strict inequality. The statement file's `main` type matches both the live brief's `signature` and `lean` fields after whitespace normalization, which checks quantifier order, implication direction, and strict versus weak inequalities against the pinned source; no hypothesis or conclusion was altered. [#1063695] [#1302751]

## Proof lead

The target remains open at leaf node `arxiv-1908.03647.R1.H2`, declaration [`OMA.R_arxiv_1908_03647_R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/2ab7933c56a7533e40ddb30a3667d4ec2b3d01ff/reductions/arxiv-1908.03647.R1.lean#L99-L102) (id [#1302749]). Conditional, unverified lead: introduce the displayed antecedents in order and isolate the final conclusion as an auxiliary lemma `arxiv_1908_03647_R1_H2_conclusion`; check that each intermediate implication direction and strictness matches the source type. This is an unverified structural lead derived from the pinned source; no source in the pool supplies a proof of this leaf. [#1063695] [#1302751]

The formal scope is exactly the Lean declarations in the pinned tree (`statements/arxiv-1908.03647.lean` and the reduction/proof files listed above); no semantic strengthening or weakening outside those types was checked. [#1063695] [#1302751]

## Verification

Checked 2026-12-16 (UTC) against wiki pinned index `2ab7933c56a7533e40ddb30a3667d4ec2b3d01ff` and upstream `main` `07f4ec605635e849018ba1647dca3aaa68240409`. Exact root path `statements/arxiv-1908.03647.lean` lines 22–26 for the root declaration, no accepted solution path, reduction files `reductions/arxiv-1908.03647.R1.lean`, and open leaf declaration paths include [`OMA.R_arxiv_1908_03647_R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/2ab7933c56a7533e40ddb30a3667d4ec2b3d01ff/reductions/arxiv-1908.03647.R1.lean#L99-L102). Pinned Git blobs: `proofs/arxiv-1908.03647.R1.H1.lean` sha1 `081e37cdb00f7163133bade591882197538f65db` (sha256 `8dca411b0e5d917f66c7a9761cc90122f86322ed69ffd76b82940607029061fe`); `reductions/arxiv-1908.03647.R1.lean` sha1 `f898ef81a8a0652855991b2b95d915089bf5e9b4` (sha256 `ca6f83ff7e919f077280f2c5e2dbff6c2bd212b0a2fb9c080ccf68b29f76392a`); `statements/arxiv-1908.03647.lean` sha1 `bd1cab752f6b75b5ffc5843d66c3b6e3d7309406` (sha256 `e1cf027c25e1d527c5912f8761458384bc40ab871b038aed73d052575ec7d106`); these bytes were verified identical at the pinned index, the served declaration revision, and upstream `main` `07f4ec605635e849018ba1647dca3aaa68240409`. The statement, reduction and proof files were parsed and reviewed, root and result types and polarity/statuses were matched to the source, citations were matched to live declaration records, and the frontier/leaf data were reconciled against fresh live reads. Limitations: no independent Lean build or desk check was run, claim status was not checked, and no wiki write was made. [#1063695] [#1302751]
