## Summary

**Left to Solve ID** `Erdos552.erdos_552.parts.ii`

Erdős Problem 552 — ii

[Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos552.erdos_552.parts.ii). Formal statement [Pinned catalog Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/552.lean#L60).

```lean
theorem erdos_552.parts.ii :
    ∀ (c : ℝ), 0 < c →
      Set.Infinite {n : ℕ |
        (SimpleGraph.graphRamsey (SimpleGraph.cycleGraph 4)
          (completeBipartiteGraph (Fin 1) (Fin n)) : ℝ) ≤ (n : ℝ) + Real.sqrt n - c}
```

## Reduction tree

- `Erdos552.erdos_552.parts.ii.R1` uses the conditional theorem `OMA.R_Erdos552_erdos_552_parts_ii_R1.main` [#1007410] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos552.erdos_552.parts.ii.R1.lean#L51-L67).

```lean
H1 → H2 → H3 → type_of% @Erdos552.erdos_552.parts.ii
```

## Open hypotheses

### `Erdos552.erdos_552.parts.ii.R1.H3`

`OMA.R_Erdos552_erdos_552_parts_ii_R1.H3` [#1007408] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos552.erdos_552.parts.ii.R1.lean#L29-L34).

```lean
let f := fun n : ℕ => graphRamsey (cycleGraph 4) (completeBipartiteGraph (Fin 1) (Fin n)) ∀ K B : ℕ, ∃ n p : ℕ, B < n ∧ p.Prime ∧ n ≤ p^2 ∧ (∀ r : ℕ, r.Prime → n ≤ r^2 → p ≤ r) ∧ ((Ico n (p^2)).filter (fun i => f (i+1) = f i)).card + p + K + 1 ≤ ((Ico n (p^2)).filter (fun i => f (i+1) = f i+2)).card + Nat.sqrt n
```

## Useful lemmas

- `Erdos552.erdos_552.parts.ii.R1.H1` is discharged by `OMA.solution` [#195244] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/proofs/Erdos552.erdos_552.parts.ii.R1.H1.lean#L535-L544).

```lean
OMA.R_Erdos552_erdos_552_parts_ii_R1.H1
```
- `Erdos552.erdos_552.parts.ii.R1.H2` is discharged by `OMA.solution` [#195261] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/proofs/Erdos552.erdos_552.parts.ii.R1.H2.lean#L467-L472).

```lean
OMA.R_Erdos552_erdos_552_parts_ii_R1.H2
```

## Attempts and obstacles

- `Erdos552.erdos_552.parts.ii` (known_barrier). Ramsey bound open Break point reported as Stability partial.
- `Erdos552.erdos_552.parts.ii` (known_barrier). Infinitely many n with R(C4,K1n) &lt;= n+sqrt(n)-c Break point reported as Erdos 552(ii) open.
- `Erdos552.erdos_552.parts.ii` (known_barrier). direct proof attempt triage for Erdos552.erdos_552.parts.ii: theorem erdos_552.parts.ii : ∀ (c : ℝ), 0 &lt; c → Set.Infinite {n : ℕ | (SimpleGraph.graphRamsey (SimpleGraph.cycleGraph 4) (completeBipartiteGraph (Fin 1) (Fin n)) : ℝ) ≤ (n : ℝ) + Real.sqrt n - c} Break point reported as DEAD END: Strengthening/correction to the caveat in note2049163: the saturated family rules out ORDINARY subgraph containment in polarity graphs of orderr&lt;2d, too. Every injective adjacency-preserving embedding of a C4-saturated graph into a C4-free host is automatically induced on its verteximage. Indeed, any extra edge between images of nonadjacent Gvertices closes the existing three-edge Gpath.

[Failure records](https://wiki.lefttosolve.com/api/failures?target=Erdos552.erdos_552.parts.ii)

**Proof lead (unverified).** Prove a telescoping identity for f on [n,p²), separating increments zero, one and two. Then seek unbounded excess of the increment-two count over the flat count after the displayed corrections, retaining that p is the least prime whose square is at least n.

### Verification

Checked 2026-12-10 against wiki index `df2f84311089e48341b6b83fdcdb3197eba3479e` and upstream main `fa0ae2353c75a8236c214f266e73297a6c40fe60`. Exact proof paths checked: `proofs/Erdos552.erdos_552.parts.ii.lean`, `proofs/Erdos552.erdos_552.parts.ii.R1.H3.lean`. The LTS pending-path snapshot at `2026-12-10T18:02:05.473Z` returned no earlier open PR for those paths.
