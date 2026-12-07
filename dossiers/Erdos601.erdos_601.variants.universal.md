# Erdős–Hajnal–Milner conjecture

**Left to Solve ID** `Erdos601.erdos_601.variants.universal`

Prove the path-or-independent-set assertion for successor-limit ordinals, split below and above omega1^(omega0+2). [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/601.lean#L76) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos601.erdos_601.variants.universal)

## Reduction and accepted work

The selected route splits the root into the following exact open inputs; every reduction remains conditional on its hypotheses. [R2](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos601.erdos_601.variants.universal.R2.lean)

The selected route lists its open inputs below.

## Remaining Lean goal

- `Erdos601.erdos_601.variants.universal.R2.H1` · [Lean declaration 912408](https://wiki.lefttosolve.com/api/decl/912408).

```lean
∀ α : Ordinal.{0}, Order.IsSuccLimit α → α < Ordinal.omega 1 ^ (Ordinal.omega0 + 2) → Erdos601.HasPathOrIndepSetOfType α
```
- `Erdos601.erdos_601.variants.universal.R2.H2` · [Lean declaration 912409](https://wiki.lefttosolve.com/api/decl/912409).

```lean
∀ α : Ordinal.{0}, Order.IsSuccLimit α → Ordinal.omega 1 ^ (Ordinal.omega0 + 2) ≤ α → Erdos601.HasPathOrIndepSetOfType α
```

## Proof lead

Treat the two ordinal ranges as separate transfinite-induction problems. For H1 seek a decomposition of successor-limit ordinals below omega1^(omega0+2) compatible with HasPathOrIndepSetOfType; for H2 identify the obstruction to extending that decomposition above the cutoff. Do not infer the universal result from a countable-ordinal special case. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/Erdos601.erdos_601.variants.universal.lean`, `proofs/Erdos601.erdos_601.variants.universal.R2.H1.lean`, `proofs/Erdos601.erdos_601.variants.universal.R2.H2.lean`. The checks cover the indexed declarations and exact proof paths. Pending submissions and desk availability were not checked; no proof was compiled or submitted. [Frontier](https://wiki.lefttosolve.com/api/frontier/Erdos601.erdos_601.variants.universal)
