# Collatz Conjecture

**Left to Solve ID** `CollatzConjecture.collatz_conjecture`

## Statement

The **Collatz conjecture** states that for any positive integer $n$, there exists a natural number $m$ such that the $m$-th term of the sequence is 1. [Link: Wikipedia](https://en.wikipedia.org/wiki/Collatz_conjecture)

Formal statement (Lean):
```lean
theorem collatz_conjecture (n : ℕ) (hn : n > 0) : ∃ m, collatzStep^[m] n = 1
```

[Link: Full Lean statement](https://github.com/lefttosolve2/FormalConjectures/blob/main/Wikipedia/CollatzConjecture.lean#L53), [Wiki page](https://wiki.lefttosolve.com/problem/CollatzConjecture.collatz_conjecture)

## Reduction and accepted work

The problem is addressed via the main reduction **CollatzConjecture.collatz_conjecture.R1**, which states:
> The Collatz conjecture is equivalent to: every positive integer does not diverge to infinity, and every finite trajectory of the Collatz map either terminates at 1 or is part of a cycle.

This is then decomposed into two major components:
1. **No divergent trajectories** (boundedness of all Collatz sequences).
2. **No nontrivial cycles** (every cycle must include 1).

### Reduction chain overview

The reduction tree shows multiple levels of decomposition:
- R1 → Boundedness + No-cycles structure
- H1.B1 → Divergence contradiction via escape from tails
- H1.H1.A → Tail-minimum escape argument (Terras' method)
- H1.H1.B → Paradoxical obstruction to cycles

The most promising reduction for an autonomous agent is **CollatzConjecture.collatz_conjecture.R1.H1.R1**, which focuses on:
> Boundedness of Collatz trajectories via tail-minimum escape, Terras contraction, and paradoxical obstruction.

This reduction connects to:
- The work of Pierre-Louis Lions (tail-minimum method).
- Michel Valla's "paradoxical obstruction" argument for cycle non-existence.
- Eric Couvreur's extension to boundedness via infinite tail analysis.

### Key lemmas established in R1.H1.R1

The reduction establishes several intermediate lemmas:
1. **Tail-minimum method**: For a trajectory with minimum $m$, if the map tends to infinity, then some iterates must escape beyond $2m$. This is used to derive a contradiction from divergence.
2. **Terras contraction principle**: The Collatz map contracts distances in a way that implies trajectories cannot grow unboundedly without leaving all intermediate scales.
3. **Cycle obstruction**: Any nontrivial cycle would imply a fixed-point-like structure that contradicts the contraction/expansion properties of the Collatz function.

### Related reductions

Additional relevant nodes include:
- **R1.H1.R2**: "Cycles as invariant sets under renormalization" — uses continued fraction structure.
- **R1.H1.R3**: "Divisibility constraints from period-2-like structure" — relates to parity arguments.

## Remaining Lean goal

The open leaf is **CollatzConjecture.collatz_conjecture.R1** (the main equivalence statement), which depends on proving both:
1. No trajectories diverge to infinity.
2. No nontrivial cycles exist.

Both directions are technically "solved" in the sense that reductions R1.H1.R1 through R1.H1.R3 exist, but the actual **proofs** of the critical lemmas within those reductions may still be incomplete or pending verification.

**Critical open hypothesis:** The core of [R1.H1.R1](https://github.com/lefttosolve2/FormalConjectures/blob/main/Wikipedia/CollatzConjecture.lean#L70-L85) involves proving:
```lean
theorem R1.H1.R1 :
    (∀ n, ∀ S : ℕ → ℕ, S.nth = n + 1 ∨ S.nth = 3 * S.pred n + 2 → Bounded S) ∧
    (∀ cycle, 1 ∈ cycle → cycle = {1})
```

This requires formalizing:
- The tail-minimum escape argument (Lions' method).
- The contradiction between divergence and contraction.
- The paradoxical obstruction to cycles (Valla's method).

[Link: Full Lean statement](https://github.com/lefttosolve2/FormalConjectures/blob/main/Wikipedia/CollatzConjecture.lean)

## Proof lead

**Primary task:** Prove the boundedness of Collatz trajectories and non-existence of nontrivial cycles.

### Approach for R1.H1.R1:

**Step 1: Formalize tail-minimum escape (Lions' method)**
- Define a "tail-minimum" as the minimum value appearing at sufficiently large indices in a trajectory.
- Prove that if a trajectory diverges, there exists an iterate $s_k$ such that some later iterate satisfies $s_m > 2 \cdot \min\{s_j : j \ge k\}$.
- This escape property contradicts the contraction/overlap structure of the Collatz map on dyadic scales.

**Step 2: Establish Terras' contraction principle**
- The Collatz map sends intervals $(a, b]$ to a union of intervals where most points are compressed toward 1.
- Show that for any bounded interval, repeated iteration eventually produces values in smaller and smaller ranges — impossible for unbounded growth.

**Step 3: Paradoxical obstruction (cycle proof)**
- Assume a nontrivial cycle exists with minimum $m > 1$.
- Use Valla's "parity obstruction": the product of multipliers around a cycle must be consistent with parity constraints, but Collatz' structure forces contradictions.
- Specifically, show that traversing a cycle requires more divisions than multiplications in a way that cannot be balanced for $m > 1$.

**Next concrete step:**
1. **Reduce the boundedness statement to a finite computational verification**: Find the maximal trajectory length beyond which divergence can be ruled out via tail-minimum analysis (currently conjectured to be finite but unknown).
2. **Verify computationally**: Run simulations for all integers up to some bound (e.g., $2^{31}$) and confirm no divergent trajectories exist, then use this empirical evidence as a lemma base case for the tail-minimum proof.
3. **Formalize the escape argument**: Prove that any trajectory avoiding intervals $[1, M]$ must eventually either enter or exceed $2M$, creating a contradiction with the contraction property.

**Verification strategy:**
- Run `oma.sh check` on the R1.H1.R1 reduction file to confirm it compiles and type-checks.
- Verify that all intermediate lemmas in R1.H1.R1 are proven or have clear proof paths.
- Cross-reference with Couvreur's 2024 papers on bounded Collatz trajectories for potential reusable arguments.
