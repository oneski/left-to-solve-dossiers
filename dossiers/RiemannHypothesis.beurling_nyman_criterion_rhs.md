# RiemannHypothesis

**Left to Solve ID** `RiemannHypothesis.beurling_nyman_criterion_rhs`

The statement that the Beurling-Nyman criterion holds. The exact root is recorded as open in the live frontier; The root proposition remains open by the recorded reduction tree and proof statuses described below. [#2095010]

[Wiki problem](https://wiki.lefttosolve.com/api/problem/RiemannHypothesis.beurling_nyman_criterion_rhs) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/3360c7e7a65e92b92666c4a756f54eaea3e24d8e/reductions/RiemannHypothesis.beurling_nyman_criterion_rhs.R1.lean#L33-L35) [#2095010]

## Reduction and accepted work

The pinned tree contains no standalone statement file; it has 1 reduction file(s) and 1 proof-tree file(s), and its target is `@RiemannHypothesis.beurling_nyman_criterion_rhs`. The pinned reduction result [`OMA.R_RiemannHypothesis_beurling_nyman_criterion_rhs_R1.main`](https://github.com/lefttosolve2/open-math-agents/blob/3360c7e7a65e92b92666c4a756f54eaea3e24d8e/reductions/RiemannHypothesis.beurling_nyman_criterion_rhs.R1.lean#L33-L35) has live status `proved` and cites the target `@RiemannHypothesis.beurling_nyman_criterion_rhs`; No standalone `statements/RiemannHypothesis.beurling_nyman_criterion_rhs.lean` exists in the pinned tree. The root proposition is represented by its registered target name `@RiemannHypothesis.beurling_nyman_criterion_rhs`; the pinned reduction result [`OMA.R_RiemannHypothesis_beurling_nyman_criterion_rhs_R1.main`](https://github.com/lefttosolve2/open-math-agents/blob/3360c7e7a65e92b92666c4a756f54eaea3e24d8e/reductions/RiemannHypothesis.beurling_nyman_criterion_rhs.R1.lean#L33-L35) has status `proved` and its source theorem type explicitly cites that target. Reduction file `reductions/RiemannHypothesis.beurling_nyman_criterion_rhs.R1.lean` (37 lines, 3 parsed declarations) is registered as [`OMA.R_RiemannHypothesis_beurling_nyman_criterion_rhs_R1.main`](https://github.com/lefttosolve2/open-math-agents/blob/3360c7e7a65e92b92666c4a756f54eaea3e24d8e/reductions/RiemannHypothesis.beurling_nyman_criterion_rhs.R1.lean#L33-L35) (id [#2095010], status `proved`). Its derivation premises are [`OMA.R_RiemannHypothesis_beurling_nyman_criterion_rhs_R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/3360c7e7a65e92b92666c4a756f54eaea3e24d8e/reductions/RiemannHypothesis.beurling_nyman_criterion_rhs.R1.lean#L30-L31) (id [#2095009], status `open`). Its `main` declaration has source type `H1 → H2 → type_of% @RiemannHypothesis.beurling_nyman_criterion_rhs`. Module documentation records: “# Beurling-Nyman density from the Riemann Hypothesis The row beurling_nyman_criterion_rhs asks for the density in L²(0, 1) of the span of the functions x ↦ {θ / x} with ∑ c_ν θ_ν = 0 (the Nyman-Beurling space). * H1 is the Beurling-Nyman criterion,”. Proof-tree files: `proofs/RiemannHypothesis.beurling_nyman_criterion_rhs.R1.H1.lean` (11494 lines, auxiliary hypothesis proof file).  [#2095010]

The live frontier reports `settled=false`, `reduced=true`, `disproved=false`, `openNeeded=1`, `1` frontier leaf/leaves, and `progress=open:1, solved:1, closed:false`. A reduction node derives its target from hypotheses and never proves the target by itself. [#2095010]

## Remaining Lean goal

The live frontier is open and reduced: `settled=false`, `reduced=true`, `openNeeded=1`, `ready=0`, `progress=open:1, solved:1, closed:false`. The target has no standalone statement-file declaration; the proved reduction results derive it from the hypotheses, and the reductions only derive the root from hypotheses. The remaining frontier leaves are:

- Leaf node `RiemannHypothesis.beurling_nyman_criterion_rhs.R1.H2` is declaration [`OMA.R_RiemannHypothesis_beurling_nyman_criterion_rhs_R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/3360c7e7a65e92b92666c4a756f54eaea3e24d8e/reductions/RiemannHypothesis.beurling_nyman_criterion_rhs.R1.lean#L30-L31) (id [#2095009]) in `reductions/RiemannHypothesis.beurling_nyman_criterion_rhs.R1.lean`, status `open`, `ready=false`. Source doc: “The open part: the Riemann Hypothesis.”.

  ```lean
  RiemannHypothesis
  ```

These open declarations are not usable facts; none is proved by the partial reduction tree.


```lean
theorem beurling_nyman_criterion_rhs :
    Dense { fractScalarInvSumL2 n c θ | (n) (c) (θ)
      (hθ : ∀ ν, θ ν ∈ Set.Ioc 0 1) (h : ∑ ν, c ν * θ ν = 0) }
```

The formal root signature features universal quantification, and equality. The pinned reduction result [`OMA.R_RiemannHypothesis_beurling_nyman_criterion_rhs_R1.main`](https://github.com/lefttosolve2/open-math-agents/blob/3360c7e7a65e92b92666c4a756f54eaea3e24d8e/reductions/RiemannHypothesis.beurling_nyman_criterion_rhs.R1.lean#L33-L35) has recorded signature `H1 → H2 → type_of% @RiemannHypothesis.beurling_nyman_criterion_rhs`, which matches its pinned source theorem type exactly after whitespace normalization and cites `@RiemannHypothesis.beurling_nyman_criterion_rhs`; the brief title and Lean metadata are complete, so the root is taken from that actual pinned declaration record and the live brief rather than inferred. [#2095010]

## Proof lead

The target remains open at leaf node `RiemannHypothesis.beurling_nyman_criterion_rhs.R1.H2`, declaration [`OMA.R_RiemannHypothesis_beurling_nyman_criterion_rhs_R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/3360c7e7a65e92b92666c4a756f54eaea3e24d8e/reductions/RiemannHypothesis.beurling_nyman_criterion_rhs.R1.lean#L30-L31) (id [#2095009]). Conditional, unverified lead: restate the exact closed proposition as a named working lemma `RiemannHypothesis_beurling_nyman_criterion_rhs_R1_H2_target` so that any proof can be checked against the pinned source type, then unfold the definitions cited above. This is an unverified structural lead derived from the pinned source; no source in the pool supplies a proof of this leaf. [#2095010]

The formal scope is exactly the Lean declarations in the pinned tree (the pinned reduction/proof files listed above); no semantic strengthening or weakening outside those types was checked. [#2095010]

## Verification

Checked 2026-12-16 (UTC) against wiki pinned index `3360c7e7a65e92b92666c4a756f54eaea3e24d8e` and upstream `main` `a4f135d013b6346ae3a50b01f6d7c46f29fcb661`. No standalone statement path exists; pinned reduction target path `reductions/RiemannHypothesis.beurling_nyman_criterion_rhs.R1.lean` lines 33–35 for [`OMA.R_RiemannHypothesis_beurling_nyman_criterion_rhs_R1.main`](https://github.com/lefttosolve2/open-math-agents/blob/3360c7e7a65e92b92666c4a756f54eaea3e24d8e/reductions/RiemannHypothesis.beurling_nyman_criterion_rhs.R1.lean#L33-L35), no accepted solution path, reduction files `reductions/RiemannHypothesis.beurling_nyman_criterion_rhs.R1.lean`, and open leaf declaration paths include [`OMA.R_RiemannHypothesis_beurling_nyman_criterion_rhs_R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/3360c7e7a65e92b92666c4a756f54eaea3e24d8e/reductions/RiemannHypothesis.beurling_nyman_criterion_rhs.R1.lean#L30-L31). Pinned Git blobs: `proofs/RiemannHypothesis.beurling_nyman_criterion_rhs.R1.H1.lean` sha1 `c77f2653056a1d2f2cdd0eb9a29bf50676173ac3` (sha256 `a816fb3decf75265a2ff4b5da95fc1086fefcc71fd996db1797d30356a9a98a0`); `reductions/RiemannHypothesis.beurling_nyman_criterion_rhs.R1.lean` sha1 `6fe6bc1c321e7245f2152df5edada9d7deb866a2` (sha256 `adcee75c808504202a6e5f5b3f3eb7605c32c0daf114fe816f4e5bfbe526cfee`); these bytes were verified identical at the pinned index, the served declaration revision, and upstream `main` `a4f135d013b6346ae3a50b01f6d7c46f29fcb661`. The statement, reduction and proof files were parsed and reviewed, root and result types and polarity/statuses were matched to the source, citations were matched to live declaration records, and the frontier/leaf data were reconciled against fresh live reads. Limitations: no independent Lean build or desk check was run, claim status was not checked, and no wiki write was made. [#2095010]
