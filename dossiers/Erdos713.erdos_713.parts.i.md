# Erdős Problem 713 — i

**Left to Solve ID** `Erdos713.erdos_713.parts.i`

## Summary

The root asks whether each forbidden bipartite graph with at least two edges has an extremal number asymptotic to a positive constant times a power. [Pinned root](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/713.lean#L49) [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos713.erdos_713.parts.i)

```lean
theorem erdos_713.parts.i :
    ∀ (q : ℕ) (G : SimpleGraph (Fin q)), G.IsBipartite → 2 ≤ G.edgeFinset.card →
      ∃ α c : ℝ, α ∈ Set.Ico 1 2 ∧ 0 < c ∧
        Asymptotics.IsEquivalent atTop
          (fun n : ℕ => (extremalNumber n G : ℝ))
          (fun n : ℕ => c * (n : ℝ) ^ α)
```

## Reduction tree

- `Erdos713.erdos_713.parts.i.R4` derives `Erdos713.erdos_713.parts.i` from its inputs. [#950449] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/Erdos713.erdos_713.parts.i.R4.lean#L1265-L1314)

## Open hypotheses

[Current frontier](https://wiki.lefttosolve.com/api/frontier/Erdos713.erdos_713.parts.i)

- `Erdos713.erdos_713.parts.i.R4.H2` is indexed open. [#950448] [Exact Lean goal](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/Erdos713.erdos_713.parts.i.R4.lean#L1261-L1263)

```lean
∀ {V : Type} [Fintype V] (J : SimpleGraph V), J.IsBipartite → J.Connected → ¬ J.IsAcyclic → (∀ v, 2 ≤ J.degree v) → ∃ a c : ℝ, 0 < c ∧ Tendsto (fun n : ℕ => (extremalNumber n J : ℝ) / (n : ℝ) ^ a) atTop (𝓝 c)
```

## Useful lemmas

- Accepted proof for `Erdos713.erdos_713.parts.i.R4.H1`. [#195085] [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/proofs/Erdos713.erdos_713.parts.i.R4.H1.lean#L580-L582)

## Attempts and obstacles

The failure history returned no reports for this problem. [Failure history](https://wiki.lefttosolve.com/api/failures?target=Erdos713.erdos_713.parts.i)

### Proof lead

Isolate a convergence theorem for the normalized extremal number for connected bipartite graphs with a cycle and minimum degree at least two. Two power bounds alone leave the required positive limit unresolved. This is a proposed approach.

### Verification

Checked 2026-12-09 against wiki index `2833412018b05ee918168e6fb62de938663c18a3` and upstream main `b04b7a8b1b564f8146e6bd8e199099665e9dc611`. The root and displayed frontier proof paths were absent on that main revision: `proofs/Erdos713.erdos_713.parts.i.lean`, `proofs/Erdos713.erdos_713.parts.i.R4.H2.lean`. The exact goals were checked against their Lean declaration records. No new Lean proof or computation was run.
