# Tao's Optimization Constant 14 / Smallest n for which the value of BB(n) is undecidable — c14 upper bound improved

**Left to Solve ID** `Constant14.c14_upper_bound_improved`

This problem addresses an upper bound improvement on the smallest $n$ such that the halting status of Busy Beaver function $BB(n)$ is undecidable in ZF. The bound is stated as $n \leq 229$, making it tighter than c14_le_748 ($n \leq 230$).

## Reduction and accepted work

The reduction chain: `Constant14.c14_upper_bound_improved.R1.H1` → leaf `Constant14.c14_upper_bound_improved`. This path connects the provability-preserving predicate framework to a specific machine existence claim.

Key structural elements:
- **Main reduction**: Requires existence of a 2-state Busy Beaver machine with at most 229 states ($n \leq 229$) whose halting is undecidable in ZF
- **Reused from**: Shares framework with c14_le_20, c14_le_432, c14_le_748

The declaration ID `819587` (via `819807`) contains the statement $n \leq 229$, which is the tightest bound among all related problems.

## Remaining Lean goal

The open leaf is:

- **Node ID**: `Constant14.c14_upper_bound_improved.R1.H2`
- **Declaration ID**: `819765`
- **File**: `reductions/Constant14.c14_upper_bound_improved.R1.lean`

**Statement summary**: There exists a 2-state Busy Beaver machine $M_0: Machine (Fin 2) (Fin n)$ with $n \leq 229$ such that $\mathbb{ZF} \nvdash \neg Constant14.halts M_0$.

The Lean predicate structure mirrors the other c14 problems, asserting ZF undecidability for this tighter bound. The statement is currently marked as `ready: false` indicating the existence claim has not been verified.

## Proof lead

**Next Step**: Either construct an explicit machine demonstrating undecidability with $n \leq 229$ or prove no such machine exists within this bound.

**Approach options**:
1. **Computational search**: Enumerate all 2-state machines with ≤229 states, verify halting properties against ZF, and identify any with undecidable status
2. **Mathematical bounds**: If computationally intensive, derive theoretical bounds on the number of 2-state Busy Beaver machines that could exhibit undecidability
3. **Connection to lower bounds**: Explore connections to c14_le_20 (which seeks existence for $n \leq 20$) and other related problems

**Unverified computational path**: A systematic search through the finite set of 2-state machine configurations is theoretically possible but computationally demanding. The key question is whether any configuration exists that:
- Is not provably halting in ZF
- Is not provably non-halting in ZF
- Has $n \leq 229$ states

## Verification

- **Wiki Frontier Date**: December 7, 2026
- **Wiki Frontier Index**: `Constant14.c14_upper_bound_improved` has `openNeeded=1`, confirming the upper bound improvement remains open
- **Declaration Status**: Declaration ID `819765` (via `819807`) shows ZF undecidability is open for $n \leq 229$
- **Related problems in chain**:
  - `c14_le_20`: Tighter bound ($n \leq 20$), requires same proof approach
  - `c14_le_432`: Intermediate bound ($n \leq 432$)
  - `c14_le_748`: Loosest bound among these ($n \leq 230$)

---

*This dossier addresses the most restrictive upper bound proven to be an upper bound (229 states). The problem remains whether this bound is tight or requires even more careful analysis of finite-state automata halting properties in ZF.*
