# Tao's Optimization Constant 14 — BB(432) undecidability

**Left to Solve ID** `Constant14.c14_le_432`

The question asks for the smallest n such that ZFC cannot determine the halting status of Busy Beaver function M(n), at n=432 · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/main/statements/Constant14.c14_le_432.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Constant14.c14_le_432)

## Reduction and accepted work

The selected conditional route is Constant14.c14_le_432.R1.H3. Its reduction theorem composes the hypotheses; the leaves below are the remaining inputs on this route.

No accepted sibling proof file appears in the checked upstream proof tree. The reduction remains conditional on the listed leaves.

## Remaining Lean goal

- `Constant14.c14_le_432.R1.H3` · [Pinned declaration record 818767](https://wiki.lefttosolve.com/api/decl/818767). There exists a 2-state Busy Beaver machine M₀ with 230 tape symbols such that ZFC cannot prove M₀ does not halt.

  ```lean
  ∃ (M₀ : BusyBeaver.Machine (Fin 2) (Fin 230)) (P : SetTheorySentence → SetTheorySentence), (M₀.IsHalting → Entailment.Provable 𝗭𝗙 ⊥) ∧ (∀ φ, Entailment.Provable 𝗭𝗙 φ → Entailment.Provable 𝗭𝗙 (P φ)) ∧ (∀ φ ψ, Entailment.Provable 𝗭𝗙 (P (φ 🡒 ψ) 🡒 (P φ 🡒 P ψ))) ∧ (∀ φ, Entailment.Provable 𝗭𝗙 (P φ 🡒 P (P φ))) ∧ (∀ ψ, ∃ L, Entailment.Provable 𝗭𝗙 (L 🡘 (P L 🡒 ψ))) ∧ Entailment.Provable 𝗭𝗙 (P ⊥ 🡒 Constant14.halts M₀)
  ```

## Proof lead

For this leaf, demonstrate ZFC limitations for a specific Busy Beaver machine. Key steps: (1) use Gödel incompleteness to show undecidability of halting properties at the given complexity bound, (2) construct explicit set-theoretic predicates whose truth values correspond to machine behavior, (3) prove the mapping preserves logical structure while exposing ZFC's inherent limitations. This is an unverified research lead.

## Verification

Checked 2026-12-07 against [wiki index](https://wiki.lefttosolve.com/api/frontier/Constant14.c14_le_432). The problem record was open with openNeeded=1; the repository had no dossier at this path. No accepted proof sources were found in checked upstream revisions; no computation or Lean-checking was performed. [Frontier](https://wiki.lefttosolve.com/api/frontier/Constant14.c14_le_432)
