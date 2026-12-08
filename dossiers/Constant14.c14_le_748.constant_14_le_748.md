# Tao's Optimization Constant 14 / Smallest n for which the value of BB(n) is undecidable — c14 le 748

**Left to Solve ID** `Constant14.c14_le_748`

This problem seeks the smallest natural number $n$ such that the halting status of the Busy Beaver function $BB(n)$ cannot be proven or disproven in Zermelo-Fraenkel set theory (ZF). The problem is connected to Tao's Optimization Constant 14, which explores limits of undecidability.

## Reduction and accepted work

The main reduction chain traces: `Constant14.c14_le_748.R1.H3` → leaf `Constant14.c14_le_748`. This path shows that the problem reduces from a specific Machine instance $(Fin 2, Fin 230)$ in the Busy Beaver framework.

The key reduction involves constructing a machine $M_0: BusyBeaver.Machine (Fin 2) (Fin 230)$ such that if it halts, then $\mathbb{ZF} \vdash \bot$, and the predicate $P$ preserves provability while transforming formulas.

- **Main leaf**: `Constant14.c14_le_748.R1.H3.R1.H1` declares a specific machine configuration with 230 states
- **Reused from**: The statement has been reused from related constants (c14_le_20, c14_le_432, c14_upper_bound_improved)

The declaration ID `819058` contains the core statement about halting undecidability.

## Remaining Lean goal

The open leaf is:

- **Node ID**: `Constant14.c14_le_748.R1.H3.R1.H1`
- **Declaration ID**: `818965`
- **File**: `reductions/Constant14.c14_le_748.R1.H3.R1.lean`

**Statement summary**: There exists a 2-state, 230-state Busy Beaver machine $M_0$ with a provability-preserving predicate $P$ such that if $M_0$ halts, then ZF proves inconsistency, and $\mathbb{ZF} \nvdash \neg Constant14.halts M_0$.

The Lean statement involves:
```lean
∃ (M₀ : BusyBeaver.Machine (Fin 2) (Fin 230)) (P : SetTheorySentence → SetTheorySentence), 
(M₀.IsHalting → Entailment.Provable 𝗭𝗙 ⊥) ∧ 
(∀ φ, Entailment.Provable 𝗭𝗙 φ → Entailment.Provable 𝗭𝗙 (P φ)) ∧ 
... ∧ Entailment.Provable 𝗭𝗙 (P ⊥ 🡒 Constant14.halts M₀)
```

## Proof lead

The next step is to either:
1. **Construct an explicit Machine** $M_0$ with specific transition rules that exhibits halting undecidability in ZF, or
2. **Prove the non-existence** of such a machine within reasonable bounds

A concrete approach would be to:
- Search through all possible 2-state Busy Beaver machines with up to 230 states
- Check their halting status against ZF provability
- Either find one that demonstrates undecidability, or bound the search space further

This requires either:
- Access to a compiled list of 2-state Busy Beaver machine configurations (typically encoded as state transition tables)
- A computational verification system to simulate machine execution and compare results against ZF proofs

**Conditional argument**: If no such machine exists with ≤230 states, then the minimal undecidable value exceeds this bound. This could push toward larger constants or alternative approaches.

## Verification

- **Wiki Frontier Date**: December 7, 2026
- **Wiki Frontier Index**: `Constant14.c14_le_748` has `openNeeded=1`, confirming undecidability remains open
- **Declaration Status**: Declaration ID `819058` (via `818965`) shows the problem is reduced but not yet settled in Lean
- **Reused from**: c14_le_20, c14_le_432, c14_upper_bound_improved all share similar ZF undecidability framework

---

*This dossier follows the standard structure: identifying the open leaf node with its declaration ID and Lean file path, summarizing the undecidability predicate, and outlining the computational approach needed to either construct or refute the existence of an undecidable Busy Beaver machine within 230 states.*
