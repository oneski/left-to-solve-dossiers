# Open Quantum Problem 23: SIC-POVMs — hasSICPOVM 68

**Left to Solve ID** `OpenQuantumProblem23.hasSICPOVM_68`

Benchmark open subproblem: existence of a SIC-POVM in dimension $68$.

[Lean statement](https://wiki.lefttosolve.com/api/problem/OpenQuantumProblem23.hasSICPOVM_68); [wiki problem](https://wiki.lefttosolve.com/api/problem/OpenQuantumProblem23.hasSICPOVM_68).

## Reduction and accepted work

The supplied frontier selects this reduction route: [`OpenQuantumProblem23.hasSICPOVM_68.R1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/OpenQuantumProblem23.hasSICPOVM_68.R1.lean) → [`OpenQuantumProblem23.hasSICPOVM_68.R1.H1.R1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/OpenQuantumProblem23.hasSICPOVM_68.R1.H1.R1.lean). Each reduction derives its target from its hypotheses; it is not a proof of those hypotheses.

- [Accepted `OpenQuantumProblem23.hasSICPOVM_68.R1.H1.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/OpenQuantumProblem23.hasSICPOVM_68.R1.H1.R1.H2.lean) supplies `OpenQuantumProblem23.hasSICPOVM_68.R1.H1.R1.H2`. This closes that sibling obligation, not the frontier leaf below.
- [Accepted `OpenQuantumProblem23.hasSICPOVM_68.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/OpenQuantumProblem23.hasSICPOVM_68.R1.H2.lean) supplies `OpenQuantumProblem23.hasSICPOVM_68.R1.H2`. This closes that sibling obligation, not the frontier leaf below.

## Remaining Lean goal

Open leaf: **`OpenQuantumProblem23.hasSICPOVM_68.R1.H1.R1.H1`** — [declaration record](https://wiki.lefttosolve.com/api/decl/944052); [pinned source](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/OpenQuantumProblem23.hasSICPOVM_68.R1.H1.R1.lean#L21-L36) . The exact remaining proposition is:

```lean
let ex := fun (N : ℕ) (n : ℤ) => Complex.exp (2 * Real.pi * Complex.I * (n : ℂ) / (N : ℂ)) let g := fun (x : ZMod 68 × ZMod 4420) => ex 68 ((x.1.val : ℤ) ^ 2 + (x.1.val : ℤ) * (x.2.val : ℤ)) * ex 8840 (4486 * (x.2.val : ℤ) ^ 2) let ε := fun (x : ZMod 68 × ZMod 4420) => ((((x.1.val : ℤ) + (x.2.val : ℤ) : ℤ) : ZMod 68), (((65 * (x.1.val : ℤ) + 66 * (x.2.val : ℤ)) : ℤ) : ZMod 4420)) let ι := fun (i j : ZMod 68) => ((((2 * (j.val : ℤ) - (i.val : ℤ)) : ℤ) : ZMod 68), (((65 * (j.val : ℤ)) : ℤ) : ZMod 4420)) let u : ℝ := (67 + Real.sqrt 4485) / 2 ∃ (E : ZMod 68 × ZMod 4420 → ℂ) (τ : ℂ →+* ℂ), (∃ C : ℂ, C ≠ 0 ∧ ∀ x y, g (x + y) / (g x * g y) * E x * E y = C + (∑ z, E (y - z) * E z * g z * E (x - z)) / (Real.sqrt 300560 : ℂ)) ∧ (∀ x, E x = E (ε x)) ∧ E 0 = (Real.sqrt u : ℂ) ^ 3 ∧ (∀ i j, (i, j) ≠ (0, 0) → ‖τ (E (ι i j))‖ = 1)
```

The frontier lists no ready reuse proof or same-statement candidate for this leaf. No reuse submission or `oma.sh check` was attempted.

## Proof lead

Construct an exact algebraic table for E, reduce entries using epsilon-orbits, and certify the convolution identity in a specified number field. Then define the complex ring homomorphism tau and prove every required norm equality; floating-point SIC data would not certify this leaf.

This lead is conditional and unverified; no new Lean proof or computation was checked for this dossier.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80` (built `2026-12-07T18:41:45.201Z`). Checked the supplied upstream `main` proof-tree snapshot at `ebe92f25d4dfa0bcc7c365c3b9db0f980e670b95`: exact paths `proofs/OpenQuantumProblem23.hasSICPOVM_68.lean` and `proofs/OpenQuantumProblem23.hasSICPOVM_68.R1.H1.R1.H1.lean` are absent. Accepted proof links above were checked against that tree. The problem record exposes 11 of 11 declarations; the batch frontier and pinned declaration record identify the exact leaf independently of pagination. Full Lean sources were not compiled or independently audited. Wiki dossier lookup found no existing dossier, and the local destination was absent before writing. Pending submissions and desk availability were not checked; no claim or submission was made.
