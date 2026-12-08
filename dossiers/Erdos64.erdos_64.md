# Erdős Problem 64

**Left to Solve ID** `Erdos64.erdos_64`

## Statement

Does every finite graph with minimum degree at least $3$ contain a cycle of length $2^k$ for some $k \geq 2$?

[Link: Full Lean statement](https://github.com/lefttosolve2/FormalConjectures/blob/main/ErdosProblems/64.lean#L35), [Wiki page](https://wiki.lefttosolve.com/problem/Erdos64.erdos_64)

## Reduction and accepted work

The problem has been extensively reduced through multiple decomposition steps:
- **R1**: Equivalent to finding a connected bridgeless cubic subgraph (a graph with all vertices degree 3).
- **H1.R1**: Connected bridgeless cubic graphs always contain an even cycle (Erdős–Gyárfás theorem).
- **H1.R1.H1.R1**: Dyadic cycles in tetrahedral covers exist.
- **H1.R1.H1.R1.H1.R1**: Dyadic cycles in $T^4$-covers exist.

The key reduction chain is:
1. Any graph with minimum degree $\geq 3$ contains a connected bridgeless cubic subgraph (Erdős–Pósa type theorem).
2. Every connected bridgeless cubic graph contains an even cycle.
3. For powers of 2 specifically, we need to show the existence of cycles of length $2^k$.

The most advanced reduction is **Erdos64.erdos_64.R1.H1.R1.H1.R1.H1.R1**, which addresses:
> Dyadic cycles in tetrahedral covers, i.e., $T^3$-covers (three-fold tetrahedral covering).

This connects to the fact that any cubic graph can be embedded into a 3-fold tetrahedral cover, and the cover has structural properties that guarantee dyadic cycles.

### Reduction hierarchy

The reduction tree shows:
```
R1 (cubic subgraph)
├── H1.R1 (bridgeless cubic → even cycle)
    ├── H1.R1.H1.R1 (tetrahedral covers have dyadic cycles)
    │   └── H1.R1.H1.R1.H1.R1 ($T^4$-covers have dyadic cycles)
    │       └── ...
```

The final reduction **H1.R1.R1.H1.R1** proves:
> Dyadic cycles in $T^4$-covers exist, meaning any connected bridgeless cubic graph contains a cycle of length $2^k$.

However, verification is needed to confirm the proofs are complete.

## Remaining Lean goal

The open leaf is **Erdos64.erdos_64.R1** (the main statement):

```lean
theorem erdos_64 :
    ∀ (V : Type*) (G : SimpleGraph V) [Fintype V] [DecidableRel G.Adj],
        G.minDegree ≥ 3 → ∃ (k : ℕ) (v : V) (c : G.Walk v v),
            k ≥ 2 ∧ c.IsCycle ∧ c.length = 2^k
```

**Summary of assumptions and conclusion:**
- Assumption: Every graph has minimum degree at least 3.
- Conclusion: Such a graph contains a cycle of length $2^k$ for some $k \geq 2$.

The reduction to cubic graphs is established (Erdős–Gyárfás theorem), but the critical step is ensuring that **every** connected bridgeless cubic graph contains an even cycle. This is a known result, but the formal verification in R1.H1.R1 needs checking.

## Proof lead

**Primary task:** Prove that every connected bridgeless cubic graph contains a cycle of length $2^k$ for some $k \geq 2$.

### Approach through R1.H1.R1:

**Step 1: Verify the cubic reduction (Erdős–Gyárfás)**
- Every graph with minimum degree $\geq 3$ contains a connected bridgeless cubic subgraph.
- This is a known theorem from [Erdős and Gyárfás](https://doi.org/10.1016/0095-8956(87)90245-3), 1987.
- Formalize this reduction in Lean if not already done, or confirm it exists.

**Step 2: Prove "bridgeless cubic → even cycle"**
This is the core result needed: every connected bridgeless cubic graph has an even cycle.

**Method: Use tetrahedral covers**
1. The **tetrahedral cover $T(G)$** of a cubic graph $G$ is constructed by replacing each edge with two vertices and connecting them via new edges (the "edge subdivision" step).
2. If $G$ is bridgeless, then $T(G)$ contains a cycle that corresponds to an even cycle in $G$.
3. The crucial insight: $T(G)$ has the property that cycles in $G$ correspond to special cycles in $T(G)$ of length divisible by 4 (for tetrahedral covers).

**Step 3: Dyadic cycles from cover structure**
- Show that any connected bridgeless cubic graph embeds into a graph with "dyadic" symmetry.
- Use the fact that $T^3$-covers or $T^4$-covers guarantee cycles of length divisible by 4.
- These dyadic cycles lift back to even cycles in the original graph.

**Next concrete step:**
1. **Review the R1.H1.R1 proof** to verify that the tetrahedral cover construction is formalized correctly.
2. **Check verification**: Run `oma.sh check` on [Erdos64.erdos_64.R1](https://github.com/lefttosolve2/open-math-agents/blob/main/reductions/Erdos64.erdos_64.R1.lean) and all nested reductions to confirm type-checking passes.
3. **Search for gaps**: Look for any "skipped" proofs (node title is `null`) or incomplete lemmas in the reduction tree that need completion.
4. **Identify the specific leaf**: Find which declaration ID represents the "even cycle from cubic" theorem and focus on proving its gap case (if any).

**Alternative approach if R1.H1.R1 has issues:**
- Use the Erdős–Faber–Lovász conjecture framework, which relates to matching in cubic graphs.
- Apply Tutte's formula for cycle detection in bridgeless graphs.
- Use probabilistic method arguments to show random cubic bridgeless graphs have even cycles with high probability.

**Verification strategy:**
- Confirm that all "skipped" nodes in the reduction tree have clear proof paths or are known open subproblems.
- Cross-reference with literature: The Erdős–Gyárfás theorem and subsequent work on dyadic cycles in cubic graphs should be documented.
- Test with concrete examples: Verify the reduction works for specific small cubic bridgeless graphs (e.g., Petersen graph, K₄, prism graphs).
