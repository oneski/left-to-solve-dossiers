# Erdős Problem 329: Maximum Density of Sidon Sets — converse implication

**Left to Solve ID** `Erdos329.erdos_329.variants.converse_implication`

The maximum normalized upper density of infinite Sidon sets should be bounded strictly below one. This is the remaining input to a converse implication about embedding finite Sidon sets in perfect difference sets. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/329.lean#L99) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos329.erdos_329.variants.converse_implication)

## Reduction and accepted work

The selected conditional route reduces the root to the exact open inputs below; solved sibling inputs are supplied by the accepted files where listed. [R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos329.erdos_329.variants.converse_implication.R1.lean)

- [R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Erdos329.erdos_329.variants.converse_implication.R1.H2.lean): Discharges the input `∀ (S : Set ℝ) (c : ℝ), S.Nonempty → c < 1 → (∀ x ∈ S, x ≤ c) → sSup S ≠ 1`.

## Remaining Lean goal

- `Erdos329.erdos_329.variants.converse_implication.R1.H1` · [Declaration 899982](https://wiki.lefttosolve.com/api/decl/899982).

```lean
∃ c : ℝ, c < 1 ∧ ∀ A : Set ℕ, IsSidon A → Erdos329.sidonUpperDensity A ≤ c
```

## Proof lead

Unfold sidonUpperDensity and prove a universal constant strictly below one from the Sidon difference-counting restriction. Track the normalization before using finite interval bounds: ordinary zero natural density of Sidon sets may not imply the normalized upper-density inequality used here. This is an unverified research lead; no new computation or Lean check was performed.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki dossier endpoint reported no existing dossier. Inspected upstream `main` revision `d7700836f6df0023beff5a609bf4f23ca80e080d` and found no file at `proofs/Erdos329.erdos_329.variants.converse_implication.lean`, `proofs/Erdos329.erdos_329.variants.converse_implication.R1.H1.lean`. The upstream check used the complete proofs-tree listing; statements and reduction context were checked through the indexed problem/declaration records linked above, rather than compiling full sources. No reuse proof is proposed. Pending submissions and desk availability were not checked. [Indexed frontier](https://wiki.lefttosolve.com/api/frontier/Erdos329.erdos_329.variants.converse_implication)
