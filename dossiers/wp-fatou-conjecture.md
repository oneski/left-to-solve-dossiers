# Fatou conjecture

**Left to Solve ID** `wp-fatou-conjecture`

The Fatou conjecture concerns density of hyperbolic parameters in quadratic complex dynamics. The remaining leaf asks for arbitrarily close hyperbolic parameters to every point of a closed upper half disk.

[Wiki problem](https://wiki.lefttosolve.com/api/problem/wp-fatou-conjecture) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/statements/wp-fatou-conjecture.lean).

## Reduction and accepted work

- [wp-fatou-conjecture.R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/wp-fatou-conjecture.R1.lean). Its checked implication is `H1 → H2 → type_of% @OMA.S_wp_fatou_conjecture.main`; it composes hypotheses and is not a proof of the open input.
- [wp-fatou-conjecture.R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/wp-fatou-conjecture.R1.H2.R1.lean) — Escape-Radius Discharge and Upper-Half-Disk Metric Reduction for the Fatou Conjecture. Its checked implication is `H1 → H2 → OMA.R_wp_fatou_conjecture_R1.H2`; it composes hypotheses and is not a proof of the open input.
- Accepted sibling [wp-fatou-conjecture.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/wp-fatou-conjecture.R1.H1.lean): Component 1 of the original conjunction.
- Accepted sibling [wp-fatou-conjecture.R1.H2.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/wp-fatou-conjecture.R1.H2.R1.H1.lean): Prop := (∀ c : ℂ, ‖c‖ ≤ 2 → 0 ≤ c.im → ∀ m : ℕ, ∃ c' : ℂ, ‖c' - c‖ < 1 / ((m : ℝ) + 1) ∧ IsHyperbolicParam c') → (Dense {c : ℂ | IsHyperbolicParam c})

## Remaining Lean goal

[Exact Lean declaration](https://wiki.lefttosolve.com/api/decl/1022332)

**`wp-fatou-conjecture.R1.H2.R1.H2`** — [pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/wp-fatou-conjecture.R1.H2.R1.lean#L27-L29) (`OMA.R_wp_fatou_conjecture_R1_H2_R1.H2`).

```lean
∀ c : ℂ, ‖c‖ ≤ 2 → 0 ≤ c.im → ∀ m : ℕ, ∃ c' : ℂ, ‖c' - c‖ < 1 / ((m : ℝ) + 1) ∧ IsHyperbolicParam c'
```

The supplied frontier reports no ready reuse proof for this leaf. No adapted `OMA.solution` was proposed or downloaded, and `oma.sh check` was not run.

## Proof lead

Prove density of hyperbolic parameters in the closed upper half disk of radius two, then obtain c' inside each radius 1/(m+1). First check the exact IsHyperbolicParam definition and relate it to the dynamics convention. The approximation step is elementary only after the substantive density theorem is available. This is a proposed route, not a verified proof or a checked published-result match.

## Verification

Checked 2026-12-07. Wiki index `5f302851fdad06232e043f894cce5cc07b09bb80` (built 2026-12-07T18:41:45.201Z); formal-conjectures source revision `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. The wiki dossier endpoint returned no dossier; no local dossier existed when this file was created. Used the shared throttled `get.py` for dossier and problem records.

Upstream main snapshot `ebe92f25d4dfa0bcc7c365c3b9db0f980e670b95`: checked exact paths `proofs/wp-fatou-conjecture.lean`, `proofs/wp-fatou-conjecture.R1.H2.R1.H2.lean` against the supplied proofs-tree listing; none was present. This is a path-presence check, not a source compilation or a pending-submission audit. Problem record returned 29 of 29 declarations; pinned declaration records above are the evidence used where full Lean sources were not downloaded. Desk availability and pending submissions were not checked.
