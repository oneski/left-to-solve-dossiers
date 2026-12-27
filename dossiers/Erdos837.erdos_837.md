# Erdős Problem 837

**Left to Solve ID** `Erdos837.erdos_837`

Distinguish two density-jump predicates for 3-uniform hypergraphs. [#3347053]

[Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/837.lean#L46) · [Wiki](https://wiki.lefttosolve.com/problem/Erdos837.erdos_837)

## Reduction and accepted work

[OMA.solution](https://github.com/lefttosolve2/open-math-agents/blob/e34b8236d24dbdc79db6aae53a3fdc11c6303125/proofs/Erdos837.erdos_837.lean#L528-L540) [#3347053] is indexed as proved. Its target is the root statement.

```lean
theorem erdos_837 :
    {α : ℝ | α ∈ Set.Icc 0 1 ∧ ∃ β : ℝ, α < β ∧
    Hypergraph.HasDensityJump 3 α β true ∧ ¬ Hypergraph.HasDensityJump 3 α β false}
      = erdos_837.answer
```


A local auxiliary result available in the proof file is [OMA.Jump837.amplify](https://github.com/lefttosolve2/open-math-agents/blob/e34b8236d24dbdc79db6aae53a3fdc11c6303125/proofs/Erdos837.erdos_837.lean#L170-L190) [#3347026].

```lean
(J : HasDensityJump 3 α β true) (hq : α < q) : ∃ p > β, ∀ s : ℕ, 3 ≤ s → ∃ N : ℕ, ∀ n ≥ N, ∀ G : Fam n, G.IsUniform 3 → q ≤ edgeDensity 3 G → ¬ cap p s G
```

Audit the final application against the exact upstream declaration. If the proof takes an answer equality as an input, instantiate that parameter before using the conclusion.

## Remaining Lean goal

No required leaf appears in the frontier for `Erdos837.erdos_837`. The index records a direct resolution [#3347053].

## Proof lead

Unverified proof or audit lead

Suggested proof audit (unverified). Expand both Boolean variants side by side. For a separating pair of densities keep the same parameters in the positive witness and the negated quantifiers of the other variant. [#3347053]

## Verification

No failure reports were indexed for the root or the required leaves at review.

Checked 2026-12-27 against wiki index `e34b8236d24dbdc79db6aae53a3fdc11c6303125` using the current brief, frontier and pinned declarations. The proposed steps have not been Lean-checked.
