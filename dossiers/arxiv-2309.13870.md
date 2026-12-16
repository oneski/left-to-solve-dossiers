# Shifted strong Stanley conjecture

**Left to Solve ID** `arxiv-2309.13870`

Alexandersson and Mickler, Conjecture 4.1, The interpolation characterization and the product expansion for the monic shifted Jack polynomials are from Sections 3–4 of The structure coefficient is the monic product coefficient times the two lower hook products of the input shapes and the upper hook product of the output shape. Equality of the rational functions is expressed at all positive rational values of the Jack parameter. The exact root is recorded as open in the live frontier; no proof or reduction file exists for this problem, so the statement is open and is not a usable fact. [#1068591]

[Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2309.13870) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/statements/arxiv-2309.13870.lean#L70-L78) [#1068591]

## Reduction and accepted work

There are no reduction files and no proof files: the pinned tree contains only `statements/arxiv-2309.13870.lean`. The root [`OMA.S_arxiv_2309_13870.main`](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/statements/arxiv-2309.13870.lean#L70-L78) has live status `open`, and the brief has no results or lemmas. The statement file declares [`OMA.S_arxiv_2309_13870.Shape`](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/statements/arxiv-2309.13870.lean#L21), [`OMA.S_arxiv_2309_13870.size`](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/statements/arxiv-2309.13870.lean#L23), [`OMA.S_arxiv_2309_13870.boxes`](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/statements/arxiv-2309.13870.lean#L25), [`OMA.S_arxiv_2309_13870.arm`](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/statements/arxiv-2309.13870.lean#L28), [`OMA.S_arxiv_2309_13870.leg`](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/statements/arxiv-2309.13870.lean#L31), [`OMA.S_arxiv_2309_13870.upperHook`](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/statements/arxiv-2309.13870.lean#L34) and 7 further declarations before the root `main` declaration at [line 70](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/statements/arxiv-2309.13870.lean#L70). The statement file’s module documentation records: “# Shifted strong Stanley conjecture Alexandersson and Mickler, Conjecture 4.1, The interpolation characterization and the product expansion for the monic shifted Jack polynomials are from Sections 3–4 of The structure coefficient is the monic product coefficient times the two lower hook products of the input shapes and the upper hook product of the output ...”. The statement file has 80 lines; it records the problem definition and a placeholder root declaration, but no accepted proof work exists to cite. [#1068591]

The live frontier is unreduced and open: `settled=false`, `reduced=false`, `openNeeded=1`, `disproved=false`, one leaf, and `progress=open:1, solved:0, closed:false`. [#1068591]

## Remaining Lean goal

- Leaf node `arxiv-2309.13870` is exact declaration [`OMA.S_arxiv_2309_13870.main`](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/statements/arxiv-2309.13870.lean#L70-L78) (id [#1068591]) in `statements/arxiv-2309.13870.lean` lines 70–78, status `open`, `ready=false`; no proof file closes it. Its conclusion is the pinned statement with the following type shape: `∀ (n : ℕ) (s t v : Shape n), Antitone s → Antitone t → Antitone v → IsProductCoefficient 1 s t v 1 → ∃ U V W : Finset (Fin n × ℕ), U ⊆ boxes s ∧ V ⊆ boxes t ∧ W ⊆ boxes v ∧ U.card + V.card + W.card = size v ∧ ∀ a c : ℚ,`.

```lean
∀ (n : ℕ) (s t v : Shape n), Antitone s → Antitone t → Antitone v →
    IsProductCoefficient 1 s t v 1 →
    ∃ U V W : Finset (Fin n × ℕ),
      U ⊆ boxes s ∧ V ⊆ boxes t ∧ W ⊆ boxes v ∧
      U.card + V.card + W.card = size v ∧
      ∀ a c : ℚ, 0 < a → IsProductCoefficient a s t v c →
        hookProduct a s ∅ * hookProduct a t ∅ * hookProduct a v (boxes v) * c =
          hookProduct a s U * hookProduct a t V * hookProduct a v W
```

The formal root signature features universal quantification, existential quantification, implication, conjunction, strict inequality, and equality. The statement file's `main` type matches both the live brief's `signature` and `lean` fields after whitespace normalization, which checks quantifier order, implication direction, and strict versus weak inequalities against the pinned source; no hypothesis or conclusion was altered. [#1068591]

## Proof lead

Conditional, unverified lead: introduce the displayed antecedents in order and isolate the final conclusion as an auxiliary lemma `arxiv_2309_13870_conclusion`; check that each intermediate implication direction and strictness matches the source type. Use the pinned statement-level definitions [`OMA.S_arxiv_2309_13870.Shape`](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/statements/arxiv-2309.13870.lean#L21), [`OMA.S_arxiv_2309_13870.size`](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/statements/arxiv-2309.13870.lean#L23), [`OMA.S_arxiv_2309_13870.boxes`](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/statements/arxiv-2309.13870.lean#L25), [`OMA.S_arxiv_2309_13870.arm`](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/statements/arxiv-2309.13870.lean#L28) as the first unfolding targets. This is a conditional suggestion grounded only in the pinned source type; no proof, reduction or published adaptation was verified in this pool. [#1068591]

The formal scope is exactly the open Lean declaration in `statements/arxiv-2309.13870.lean` with its local definitions; no semantic strengthening or weakening outside that type was checked, and there is no proof file to adapt. [#1068591]

## Verification

Checked 2026-12-16 (UTC) against wiki pinned index `3e41be0aba4e4c6948a5cc3737975a2216aea20a`, served declaration index `db20ca2e9191a5537d12fe69ed3874c03e1da280` and upstream `main` `de7f5c0c3ae429b303b1304808a9af121682dad9`. Exact root path: `statements/arxiv-2309.13870.lean` lines 70–78 for the root declaration; no proof path or reduction path exists in the pinned tree. Pinned Git blobs: `statements/arxiv-2309.13870.lean` sha1 `5b65e755369a9424bbad07f014fd6fb7e0be04d3` (sha256 `63ad975e9fb62736a0b0b512e4a49b1352f5f5d636f3487d654da4558ed4b347`); these bytes were verified identical at the pinned index, the served declaration revision, and upstream `main` `de7f5c0c3ae429b303b1304808a9af121682dad9`. The statement file was parsed and reviewed, the root type and open leaf identity were matched to the live brief/frontier, and metadata was checked against fresh live reads. Limitations: no independent Lean build or desk check was run, claim status was not checked, and no wiki write was made. [#1068591]
