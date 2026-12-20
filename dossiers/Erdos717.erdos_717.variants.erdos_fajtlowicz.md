# Chromatic number versus clique subdivisions in almost all graphs

**Left to Solve ID** `Erdos717.erdos_717.variants.erdos_fajtlowicz` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos717.erdos_717.variants.erdos_fajtlowicz)

## Summary

For almost all labelled n-vertex graphs, the chromatic number exceeds a fixed positive constant times √n/log n times the largest order of a subdivided clique. [#2677680]

## Reduction tree

[`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/54eb610447ba85eccad1c2750b916d9bff561c3f/proofs/Erdos717.erdos_717.variants.erdos_fajtlowicz.lean#L10-L164) [#2677680] proves the imported statement directly.

## Open hypotheses

No active leaf remains. The indexed result has type `type_of% @Erdos717.erdos_717.variants.erdos_fajtlowicz`. [#2677680]

```lean
theorem erdos_717.variants.erdos_fajtlowicz :
    ∃ C : ℝ, 0 < C ∧
      Tendsto (fun n : ℕ =>
        (Nat.card {G : SimpleGraph (Fin n) //
          ¬ (C * (Real.sqrt n / Real.log n) * (cliqueSubdivisionNumber G : ℝ) <
            (G.chromaticNumber.toNat : ℝ))} : ℝ) / 2 ^ n.choose 2) atTop (𝓝 0)
```

## Useful lemmas

The proof counts two exceptional families. A large independent set obstructs the chromatic lower bound. A set of 4 floor(√n)+5 vertices missing at most n edges could evade the subdivision bound. Outside both families the two deterministic estimates combine, and the exceptional proportion tends to zero. [#2677680]

## Attempts and obstacles

To reuse the second estimate, take the branch vertices of a subdivision. Every missing edge needs an internal vertex on its connecting path, and those vertices must be distinct. This translates the geometric subdivision condition into an edge-count restriction on a fixed vertex subset. [#2677680]

**Verification (2026-12-20).** Wiki index `54eb610447ba85eccad1c2750b916d9bff561c3f` and GitHub main `c7efd8f3e57cd6f861a20bd67e7c66e58bffb7a3` agree on `proofs/Erdos717.erdos_717.variants.erdos_fajtlowicz.lean` at blob `c187cb27fa3acde18f65543ac8dad82dbd2a2bcb`. The statement quoted here comes from the pinned import in `FormalConjectures/ErdosProblems/717.lean#L137-L142` at Formal Conjectures revision `9097e2f90e66d2f6244209cb1c07f7120d17ec53`, blob `2497abd868bb3c657196a8e0860267284f1d5446`. No independent Lean build or desk check. [#2677680]
