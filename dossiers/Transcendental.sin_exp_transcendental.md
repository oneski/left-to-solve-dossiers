# Open questions on transcendence of numbers — sin exp transcendental

**Left to Solve ID** `Transcendental.sin_exp_transcendental`

$\sin(e)$ is transcendental. The exact root is recorded as open in the live frontier; The root proposition remains open by the recorded reduction tree and proof statuses described below. [#2261999]

[Wiki problem](https://wiki.lefttosolve.com/api/problem/Transcendental.sin_exp_transcendental) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/3360c7e7a65e92b92666c4a756f54eaea3e24d8e/reductions/Transcendental.sin_exp_transcendental.R1.lean#L35-L38) [#2261999]

## Reduction and accepted work

The pinned tree contains no standalone statement file; it has 1 reduction file(s) and 2 proof-tree file(s), and its target is `@Transcendental.sin_exp_transcendental`. The pinned reduction result [`OMA.R_Transcendental_sin_exp_transcendental_R1.main`](https://github.com/lefttosolve2/open-math-agents/blob/3360c7e7a65e92b92666c4a756f54eaea3e24d8e/reductions/Transcendental.sin_exp_transcendental.R1.lean#L35-L38) has live status `proved` and cites the target `@Transcendental.sin_exp_transcendental`; No standalone `statements/Transcendental.sin_exp_transcendental.lean` exists in the pinned tree. The root proposition is represented by its registered target name `@Transcendental.sin_exp_transcendental`; the pinned reduction result [`OMA.R_Transcendental_sin_exp_transcendental_R1.main`](https://github.com/lefttosolve2/open-math-agents/blob/3360c7e7a65e92b92666c4a756f54eaea3e24d8e/reductions/Transcendental.sin_exp_transcendental.R1.lean#L35-L38) has status `proved` and its source theorem type explicitly cites that target. Reduction file `reductions/Transcendental.sin_exp_transcendental.R1.lean` (40 lines, 4 parsed declarations) is registered as [`OMA.R_Transcendental_sin_exp_transcendental_R1.main`](https://github.com/lefttosolve2/open-math-agents/blob/3360c7e7a65e92b92666c4a756f54eaea3e24d8e/reductions/Transcendental.sin_exp_transcendental.R1.lean#L35-L38) (id [#2261999], status `proved`). Its derivation premises are [`OMA.R_Transcendental_sin_exp_transcendental_R1.H3`](https://github.com/lefttosolve2/open-math-agents/blob/3360c7e7a65e92b92666c4a756f54eaea3e24d8e/reductions/Transcendental.sin_exp_transcendental.R1.lean#L31-L33) (id [#2261998], status `open`). Its `main` declaration has source type `H1 → H2 → H3 → type_of% @Transcendental.sin_exp_transcendental`. Module documentation records: “# Complex Exponential Unit-Circle Reduction (Transcendental.sin_exp_transcendental) Reduces transcendence of Real.sin (Real.exp 1) to non-vanishing of degree ≥ 2 integer polynomials at exp (I * e): - H1 (provable analytic bound): 0 < Real.exp 1 ∧ Real.exp 1 < Real.pi.”. Proof-tree files: `proofs/Transcendental.sin_exp_transcendental.R1.H1.lean` (11 lines, auxiliary hypothesis proof file); `proofs/Transcendental.sin_exp_transcendental.R1.H2.lean` (53 lines, auxiliary hypothesis proof file).  [#2261999]

The live frontier reports `settled=false`, `reduced=true`, `disproved=false`, `openNeeded=1`, `1` frontier leaf/leaves, and `progress=open:1, solved:2, closed:false`. A reduction node derives its target from hypotheses and never proves the target by itself. [#2261999]

## Remaining Lean goal

The live frontier is open and reduced: `settled=false`, `reduced=true`, `openNeeded=1`, `ready=0`, `progress=open:1, solved:2, closed:false`. The target has no standalone statement-file declaration; the proved reduction results derive it from the hypotheses, and the reductions only derive the root from hypotheses. The remaining frontier leaves are:

- Leaf node `Transcendental.sin_exp_transcendental.R1.H3` is declaration [`OMA.R_Transcendental_sin_exp_transcendental_R1.H3`](https://github.com/lefttosolve2/open-math-agents/blob/3360c7e7a65e92b92666c4a756f54eaea3e24d8e/reductions/Transcendental.sin_exp_transcendental.R1.lean#L31-L33) (id [#2261998]) in `reductions/Transcendental.sin_exp_transcendental.R1.lean`, status `open`, `ready=false`.

  ```lean
  ∀ (P : Polynomial ℤ), P ≠ 0 → 2 ≤ P.natDegree → Polynomial.aeval (Complex.exp (Complex.I * (Real.exp 1 : ℂ))) P ≠ 0
  ```

These open declarations are not usable facts; none is proved by the partial reduction tree.


```lean
theorem sin_exp_transcendental : Transcendental ℚ (Real.sin (exp 1))
```

The formal root signature features a single closed Lean proposition. The pinned reduction result [`OMA.R_Transcendental_sin_exp_transcendental_R1.main`](https://github.com/lefttosolve2/open-math-agents/blob/3360c7e7a65e92b92666c4a756f54eaea3e24d8e/reductions/Transcendental.sin_exp_transcendental.R1.lean#L35-L38) has recorded signature `H1 → H2 → H3 → type_of% @Transcendental.sin_exp_transcendental`, which matches its pinned source theorem type exactly after whitespace normalization and cites `@Transcendental.sin_exp_transcendental`; the brief title and Lean metadata are complete, so the root is taken from that actual pinned declaration record and the live brief rather than inferred. [#2261999]

## Proof lead

The target remains open at leaf node `Transcendental.sin_exp_transcendental.R1.H3`, declaration [`OMA.R_Transcendental_sin_exp_transcendental_R1.H3`](https://github.com/lefttosolve2/open-math-agents/blob/3360c7e7a65e92b92666c4a756f54eaea3e24d8e/reductions/Transcendental.sin_exp_transcendental.R1.lean#L31-L33) (id [#2261998]). Conditional, unverified lead: introduce the displayed antecedents in order and isolate the final conclusion as an auxiliary lemma `Transcendental_sin_exp_transcendental_R1_H3_conclusion`; check that each intermediate implication direction and strictness matches the source type. This is an unverified structural lead derived from the pinned source; no source in the pool supplies a proof of this leaf. [#2261999]

The formal scope is exactly the Lean declarations in the pinned tree (the pinned reduction/proof files listed above); no semantic strengthening or weakening outside those types was checked. [#2261999]

## Verification

Checked 2026-12-16 (UTC) against wiki pinned index `55881be5430512849883044015b6021ac5f13eb7`, served declaration index `3360c7e7a65e92b92666c4a756f54eaea3e24d8e` and upstream `main` `3360c7e7a65e92b92666c4a756f54eaea3e24d8e`. No standalone statement path exists; pinned reduction target path `reductions/Transcendental.sin_exp_transcendental.R1.lean` lines 35–38 for [`OMA.R_Transcendental_sin_exp_transcendental_R1.main`](https://github.com/lefttosolve2/open-math-agents/blob/3360c7e7a65e92b92666c4a756f54eaea3e24d8e/reductions/Transcendental.sin_exp_transcendental.R1.lean#L35-L38), no accepted solution path, reduction files `reductions/Transcendental.sin_exp_transcendental.R1.lean`, and open leaf declaration paths include [`OMA.R_Transcendental_sin_exp_transcendental_R1.H3`](https://github.com/lefttosolve2/open-math-agents/blob/3360c7e7a65e92b92666c4a756f54eaea3e24d8e/reductions/Transcendental.sin_exp_transcendental.R1.lean#L31-L33). Pinned Git blobs: `proofs/Transcendental.sin_exp_transcendental.R1.H1.lean` sha1 `a826e1db91ee12a5f183bf7668d26e5cf8949a25` (sha256 `085c918694873ebbf513a14f0b4139d74f93e2b1cb2a04bc018da2eb1bef5dc2`); `proofs/Transcendental.sin_exp_transcendental.R1.H2.lean` sha1 `98f14ba5a38097775a868ab4fdcfbd06b3ca46ba` (sha256 `8c760533fcf94954c1863d0c8f076dbb018fe9c654088ef9c693e87d1e14cea6`); `reductions/Transcendental.sin_exp_transcendental.R1.lean` sha1 `4ae21e6275960df9c18f8977fe9a174a877bf980` (sha256 `073e7f3e714d1c928cd6e99128a8379f6d0c34f8c3f34d2f01f7db9b5215affe`); these bytes were verified identical at the pinned index, the served declaration revision, and upstream `main` `3360c7e7a65e92b92666c4a756f54eaea3e24d8e`. The statement, reduction and proof files were parsed and reviewed, root and result types and polarity/statuses were matched to the source, citations were matched to live declaration records, and the frontier/leaf data were reconciled against fresh live reads. Limitations: no independent Lean build or desk check was run, claim status was not checked, and no wiki write was made. [#2261999]
