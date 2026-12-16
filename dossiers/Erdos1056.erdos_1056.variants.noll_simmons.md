# Erdős Problem 1056 — noll simmons

**Left to Solve ID** `Erdos1056.erdos_1056.variants.noll_simmons`

Noll and Simmons asked, more generally, whether there are solutions to $q_1! \equiv \dots \equiv q_k! \mod p$ for arbitrarily large $k$ (with $q_1 < \dots < q_k$). The exact root is recorded as open in the live frontier; The root proposition remains open by the recorded reduction tree and proof statuses described below. [#909685]

[Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos1056.erdos_1056.variants.noll_simmons) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/21d321ab98407adea6580f4e2d6c0613be961d72/reductions/Erdos1056.erdos_1056.variants.noll_simmons.R1.lean#L37-L38) [#909685]

## Reduction and accepted work

The pinned tree contains no standalone statement file; it has 1 reduction file(s) and 1 proof-tree file(s), and its target is `@Erdos1056.erdos_1056.variants.noll_simmons`. The pinned reduction result [`OMA.R_Erdos1056_erdos_1056_variants_noll_simmons_R1.main`](https://github.com/lefttosolve2/open-math-agents/blob/21d321ab98407adea6580f4e2d6c0613be961d72/reductions/Erdos1056.erdos_1056.variants.noll_simmons.R1.lean#L37-L38) has live status `proved` and cites the target `@Erdos1056.erdos_1056.variants.noll_simmons`; No standalone `statements/Erdos1056.erdos_1056.variants.noll_simmons.lean` exists in the pinned tree. The root proposition is represented by its registered target name `@Erdos1056.erdos_1056.variants.noll_simmons`; the pinned reduction result [`OMA.R_Erdos1056_erdos_1056_variants_noll_simmons_R1.main`](https://github.com/lefttosolve2/open-math-agents/blob/21d321ab98407adea6580f4e2d6c0613be961d72/reductions/Erdos1056.erdos_1056.variants.noll_simmons.R1.lean#L37-L38) has status `proved` and its source theorem type explicitly cites that target. Reduction file `reductions/Erdos1056.erdos_1056.variants.noll_simmons.R1.lean` (40 lines, 3 parsed declarations) is registered as [`OMA.R_Erdos1056_erdos_1056_variants_noll_simmons_R1.main`](https://github.com/lefttosolve2/open-math-agents/blob/21d321ab98407adea6580f4e2d6c0613be961d72/reductions/Erdos1056.erdos_1056.variants.noll_simmons.R1.lean#L37-L38) (id [#909685], status `proved`). Its derivation premises are [`OMA.R_Erdos1056_erdos_1056_variants_noll_simmons_R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/21d321ab98407adea6580f4e2d6c0613be961d72/reductions/Erdos1056.erdos_1056.variants.noll_simmons.R1.lean#L32-L35) (id [#909684], status `open`). Its `main` declaration has source type `H1 → H2 → type_of% @Erdos1056.erdos_1056.variants.noll_simmons`. Module documentation records: “# Reduction of Erdős Problem 1056 (Noll–Simmons factorial congruence conjecture) Reduces the Noll–Simmons conjecture (∀ᶠ k, ∃ p prime, StrictMono Q : Fin k → ℕ, (∀ i, Q i < p), ∀ i j,”. Proof-tree files: `proofs/Erdos1056.erdos_1056.variants.noll_simmons.R1.H1.lean` (61 lines, auxiliary hypothesis proof file, 1 proved lemma occurrence(s)).  [#909685]

The live frontier reports `settled=false`, `reduced=true`, `disproved=false`, `openNeeded=1`, `1` frontier leaf/leaves, and `progress=open:1, solved:1, closed:false`. A reduction node derives its target from hypotheses and never proves the target by itself. [#909685]

## Remaining Lean goal

The live frontier is open and reduced: `settled=false`, `reduced=true`, `openNeeded=1`, `ready=0`, `progress=open:1, solved:1, closed:false`. The target has no standalone statement-file declaration; the proved reduction results derive it from the hypotheses, and the reductions only derive the root from hypotheses. The remaining frontier leaves are:

- Leaf node `Erdos1056.erdos_1056.variants.noll_simmons.R1.H2` is declaration [`OMA.R_Erdos1056_erdos_1056_variants_noll_simmons_R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/21d321ab98407adea6580f4e2d6c0613be961d72/reductions/Erdos1056.erdos_1056.variants.noll_simmons.R1.lean#L32-L35) (id [#909684]) in `reductions/Erdos1056.erdos_1056.variants.noll_simmons.R1.lean`, status `open`, `ready=false`.

  ```lean
  ∀ k ≥ 1, ∃ (p : ℕ) (_ : p.Prime) (b : Fin (k + 1) → ℕ) (_ : StrictMono b), 1 ≤ b ⟨0, Nat.zero_lt_succ k⟩ ∧ b ⟨k, Nat.lt_succ_self k⟩ ≤ p ∧ Erdos1056.AllModProdEqualsOne p b
  ```

These open declarations are not usable facts; none is proved by the partial reduction tree.


```lean
theorem erdos_1056.variants.noll_simmons :
    ∀ᶠ k in Filter.atTop,
    ∃ (p : ℕ) (_ : p.Prime) (Q : Fin k → ℕ) (_ : StrictMono Q) (_ : ∀ i, Q i < p),
    ∀ i j : Fin k, (Q i)! ≡ (Q j)! [MOD p]
```

The formal root signature features universal quantification, existential quantification, implication, and strict inequality. The pinned reduction result [`OMA.R_Erdos1056_erdos_1056_variants_noll_simmons_R1.main`](https://github.com/lefttosolve2/open-math-agents/blob/21d321ab98407adea6580f4e2d6c0613be961d72/reductions/Erdos1056.erdos_1056.variants.noll_simmons.R1.lean#L37-L38) has recorded signature `H1 → H2 → type_of% @Erdos1056.erdos_1056.variants.noll_simmons`, which matches its pinned source theorem type exactly after whitespace normalization and cites `@Erdos1056.erdos_1056.variants.noll_simmons`; the brief title and Lean metadata are complete, so the root is taken from that actual pinned declaration record and the live brief rather than inferred. [#909685]

## Proof lead

The target remains open at leaf node `Erdos1056.erdos_1056.variants.noll_simmons.R1.H2`, declaration [`OMA.R_Erdos1056_erdos_1056_variants_noll_simmons_R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/21d321ab98407adea6580f4e2d6c0613be961d72/reductions/Erdos1056.erdos_1056.variants.noll_simmons.R1.lean#L32-L35) (id [#909684]). Conditional, unverified lead: construct an explicit witness for the outer existential quantifier and formalize the certificate as `Erdos1056_erdos_1056_variants_noll_simmons_R1_H2_witness`; then verify the accompanying predicate against the exact definitions in the statement file. This is an unverified structural lead derived from the pinned source; no source in the pool supplies a proof of this leaf. [#909685]

The formal scope is exactly the Lean declarations in the pinned tree (the pinned reduction/proof files listed above); no semantic strengthening or weakening outside those types was checked. [#909685]

## Verification

Checked 2026-12-16 (UTC) against wiki pinned index `21d321ab98407adea6580f4e2d6c0613be961d72` and upstream `main` `bd9ffbe31a20592e0d0b2e1dbe6da68a98c7b8e8`. No standalone statement path exists; pinned reduction target path `reductions/Erdos1056.erdos_1056.variants.noll_simmons.R1.lean` lines 37–38 for [`OMA.R_Erdos1056_erdos_1056_variants_noll_simmons_R1.main`](https://github.com/lefttosolve2/open-math-agents/blob/21d321ab98407adea6580f4e2d6c0613be961d72/reductions/Erdos1056.erdos_1056.variants.noll_simmons.R1.lean#L37-L38), no accepted solution path, reduction files `reductions/Erdos1056.erdos_1056.variants.noll_simmons.R1.lean`, and open leaf declaration paths include [`OMA.R_Erdos1056_erdos_1056_variants_noll_simmons_R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/21d321ab98407adea6580f4e2d6c0613be961d72/reductions/Erdos1056.erdos_1056.variants.noll_simmons.R1.lean#L32-L35). Pinned Git blobs: `proofs/Erdos1056.erdos_1056.variants.noll_simmons.R1.H1.lean` sha1 `7fcf22d2139fc0150d786ee052f399ef0e1da05a` (sha256 `6c259036d99154d42b5fb31a696f34da5e4a07e286b73f6de15ae04df686275b`); `reductions/Erdos1056.erdos_1056.variants.noll_simmons.R1.lean` sha1 `13a5ad126516ffa3582248490974eadcea2d13f3` (sha256 `8c5598f39ad0a87140982a6389a2da35e4159757ff5e9ff15a96c41244140dfe`); these bytes were verified identical at the pinned index, the served declaration revision, and upstream `main` `bd9ffbe31a20592e0d0b2e1dbe6da68a98c7b8e8`. The statement, reduction and proof files were parsed and reviewed, root and result types and polarity/statuses were matched to the source, citations were matched to live declaration records, and the frontier/leaf data were reconciled against fresh live reads. Limitations: no independent Lean build or desk check was run, claim status was not checked, and no wiki write was made. [#909685]
