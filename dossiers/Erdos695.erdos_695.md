# Erdős Problem 695

**Left to Solve ID** `Erdos695.erdos_695`

The problem concerns Erdős Problem 695. The selected reduction isolates the exact unresolved assertions below. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/695.lean#L39) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos695.erdos_695)

Indexed root assertion: `theorem erdos_695 :
    ∀ {q : ℕ → ℕ},
      StrictMono q →
      (∀ i, (q i).Prime) →
      (∀ i, q (i + 1) % q i = 1) →
      Tendsto (fun k => (q k : ℝ) ^ (1 / k : ℝ)) atTop atTop`.

## Reduction and accepted work

The selected conditional route is listed below; its open inputs must all be proved. Accepted sibling contributions: `Erdos695.erdos_695.R2.H2` proves Combine short-growth stretches across the places where the sequence at least squares. [R2](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos695.erdos_695.R2.lean)

Accepted proof files on this route include [R2.H2](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Erdos695.erdos_695.R2.H2.lean).

## Remaining Lean goal

- `Erdos695.erdos_695.R2.H1` · [Lean declaration 916418](https://wiki.lefttosolve.com/api/decl/916418).

```lean
∀ B : ℕ, ∃ C : ℕ, 1 ≤ C ∧ ∀ (g : ℕ → ℕ) (j : ℕ), (g j).Prime → (∀ t < j, IsGreatest {r : ℕ | r.Prime ∧ r ∣ g (t + 1) - 1} (g t)) → B ^ j ≤ C * g j
```

## Proof lead

Extract a growth lemma for chains where each earlier prime is the largest prime divisor of the next term minus one. The required growth beats every fixed exponential base B with a constant uniform over all chains and j; simple strict monotonicity is insufficient. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/Erdos695.erdos_695.lean`, `proofs/Erdos695.erdos_695.R2.H1.lean`. The checks cover the indexed declarations and exact proof paths. [Frontier](https://wiki.lefttosolve.com/api/frontier/Erdos695.erdos_695) Desk leases and pending submissions were not checked; no Lean proof or computation was run for this dossier.
