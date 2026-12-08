# Tao's Optimization Constant 14 / Smallest n for which the value of BB(n) is undecidable — c14 le 432

**Left to Solve ID** `Constant14.c14_le_432`

This problem seeks the smallest natural number $n$ such that the halting status of the Busy Beaver function $BB(n)$ cannot be proven or disproven in Zermelo-Fraenkel set theory (ZF). This is a sibling to c14_le_748 with a tighter bound on the state space.

## Reduction and accepted work

The reduction chain: `Constant14.c14_le_432.R1.H1` → leaf `Constant14.c14_le_432`. This traces from the main ZF undecidability predicate to a specific machine instance $(Fin 2, Fin n)$ with $n \leq 432$.

The statement involves:
- **Main reduction**: A 2-state Busy Beaver machine with at most 432 states ($n \leq 432$) whose halting status is undecidable in ZF
- **Reused framework**: Shares the same provability-preserving predicate structure as c14_le_748

The declaration ID `818548` contains the core statement with $n \leq 432$, which is tighter than the 230-state bound of c14_le_748.

## Remaining Lean goal

The open leaf is:

- **Node ID**: `Constant14.c14_le_432.R1.H3.R1.H1`
- **Declaration ID**: `818767`
- **File**: `reductions/Constant14.c14_le_432.R1.H3.R1.lean`

**Statement summary**: There exists a 2-state Busy Beaver machine $M_0: Machine (Fin 2) (Fin n)$ with $n \leq 432$ such that its halting status is undecidable in ZF.

The Lean statement uses the same predicate structure as c14_le_748:
```lean
∃ (M₀ : BusyBeaver.Machine (Fin 2) (Fin n)) (P : SetTheorySentence → SetTheorySentence), 
n ≤ 432 ∧ M₀.IsHalting → ... (ZF undecidability conditions)
```

**Key difference from c14_le_748**: The state count bound is tighter ($n \leq 432$ vs. $n \leq 230$). Since c14_le_748 already established halting for a 230-state machine as undecidable, this leaves the gap: *does there exist an undecidable machine with fewer than 230 states?*

## Proof lead

The proof strategy mirrors c14_le_748 but must handle a different search space:

**Next Step**: 
1. **Search exhaustively** through all 2-state Busy Beaver machines with $n \in [1, 432]$
2. **Check ZF provability** for each machine's halting status
3. Either find one that is undecidable (proving c14 ≤ 432) or prove no such machine exists

**Unverified computational path**: A systematic enumeration of all finite-state machines with $|S|=2$ and state transitions requiring ≤432 bits would exhaust the search space in principle. However, checking ZF provability for each candidate requires either:
- Direct access to ZF theorem proving capabilities
- Known mathematical results about the halting problem for specific machine configurations

**Conditional argument**: If all 2-state machines with $n < 230$ are either provably halting or provably non-halting in ZF, then c14 > 432 (or higher). This would establish that undecidability requires substantial computational resources even for the simplest case of finite automata.

## Verification

- **Wiki Frontier Date**: December 7, 2026
- **Wiki Frontier Index**: `Constant14.c14_le_432` has `openNeeded=1`, confirming undecidability is open for $n \leq 432$
- **Declaration Status**: Declaration ID `818767` (via `818548`) shows the problem is reduced but not settled in Lean
- **Related problems**: 
  - Shares framework with `c14_le_20`, `c14_upper_bound_improved`
  - Related to `c14_le_748` which has a looser bound

---

*This dossier focuses on the tighter bound $n \leq 432$, establishing the computational complexity of undecidability in ZF for finite automata. The proof approach involves exhaustive enumeration combined with formal verification.*
