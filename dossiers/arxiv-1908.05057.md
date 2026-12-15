# A nonrigid simple Lie rack structure

**Left to Solve ID** `arxiv-1908.05057` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-1908.05057) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/dad99f74c9b3876ae37382876748105e89695ea8/statements/arxiv-1908.05057.lean#L54-L61)

The file formalizes Conjecture 1 of arXiv:1908.05057 that every analytic linear Lie rack structure on a simple Lie algebra is of the form `exp(F(P(x))B_x)`. It refutes the conjecture with a conjugation action by `exp(x+x²)` on traceless three-by-three matrices. [#1063726]

## Reduction and accepted work

The root [`OMA.S_arxiv_1908_05057.main`](https://github.com/lefttosolve2/open-math-agents/blob/dad99f74c9b3876ae37382876748105e89695ea8/statements/arxiv-1908.05057.lean#L54-L61) is refuted directly by the accepted [`OMA.disproof`](https://github.com/lefttosolve2/open-math-agents/blob/dad99f74c9b3876ae37382876748105e89695ea8/proofs/arxiv-1908.05057.lean#L554-L558); there are no reduction files or intermediate leaves. The proof constructs the simple Lie algebra [`TraceV`](https://github.com/lefttosolve2/open-math-agents/blob/dad99f74c9b3876ae37382876748105e89695ea8/proofs/arxiv-1908.05057.lean#L19), the bracket [`bracket`](https://github.com/lefttosolve2/open-math-agents/blob/dad99f74c9b3876ae37382876748105e89695ea8/proofs/arxiv-1908.05057.lean#L21), and the rack map [`rackMap`](https://github.com/lefttosolve2/open-math-agents/blob/dad99f74c9b3876ae37382876748105e89695ea8/proofs/arxiv-1908.05057.lean#L175) given by conjugation. The lemmas [`bracket_simple`](https://github.com/lefttosolve2/open-math-agents/blob/dad99f74c9b3876ae37382876748105e89695ea8/proofs/arxiv-1908.05057.lean#L243) and [`rack_axioms`](https://github.com/lefttosolve2/open-math-agents/blob/dad99f74c9b3876ae37382876748105e89695ea8/proofs/arxiv-1908.05057.lean#L410) verify the hypotheses, and [`tangent_rack`](https://github.com/lefttosolve2/open-math-agents/blob/dad99f74c9b3876ae37382876748105e89695ea8/proofs/arxiv-1908.05057.lean#L442) proves that the tangent bracket is the original one. The key lemma [`rack_no_scalar`](https://github.com/lefttosolve2/open-math-agents/blob/dad99f74c9b3876ae37382876748105e89695ea8/proofs/arxiv-1908.05057.lean#L521) shows that the rack map cannot be written as a scalar exponential of the bracket, using the two simple-root spaces. The disproof applies the conjectured classification to this rack and derives the contradiction. [#1063726] [#286168]

## Remaining Lean goal

None. The exact root proposition is refuted. [#1063726] [#286168]

```lean
∀ (V : Type) [NormedAddCommGroup V] [NormedSpace ℝ V] [FiniteDimensional ℝ V]
  (B : V →L[ℝ] V →L[ℝ] V), IsSimpleBracket B →
  ∀ L : V → V →L[ℝ] V, IsAnalyticRack L → HasTangentBracket L B →
    ∃ (p : ℕ) (P : MultilinearMap ℝ (fun _ : Fin p => V) ℝ) (F : ℝ → ℝ),
      InvariantSymmetric B P ∧ AnalyticOnNhd ℝ F Set.univ ∧ F 0 = 1 ∧
      ∀ x : V, L x = exp (F (P (fun _ => x)) • B x)
```

## Proof lead

The file gives one counterexample but does not classify the analytic linear Lie rack structures on simple Lie algebras. A concrete next step is to determine the moduli space of such structures and identify the additional hypothesis that excludes the conjugation example. [#286168]

## Verification

**Verification (2026-12-14).** Wiki index `dad99f74c9b3876ae37382876748105e89695ea8`. Pinned Git blobs: `statements/arxiv-1908.05057.lean` sha1 `165accfd793ecd5cb1c90028eaf9fbe3f12a20ed` (sha256 `5e0171a3e7cef125f46866fa162ecfccc9b6e00813b6689ab1d5611815b5e3d3`) and `proofs/arxiv-1908.05057.lean` sha1 `804a0643c329e91f3121f9870a4a7ed65cc9efd8` (sha256 `8f82a14b46a70ae97ef6677274e8c87ce9bd617ad7a560466c8343b77ba2547b`); both byte-identical at upstream `main` `9fb24b49cb9157032e132cbe30362f1faea2beb0`. Statement and accepted proof read in full; brief, frontier and declaration records checked live. No independent Lean build or desk check was run and no wiki write was made. [#1063726] [#286168]
