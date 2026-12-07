# Open Quantum Problem 23: SIC-POVMs — hasSICPOVM 56

**Left to Solve ID** `OpenQuantumProblem23.hasSICPOVM_56`

Construct a symmetric informationally complete quantum measurement in dimension 56. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/OpenQuantumProblems/23.lean#L320) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/OpenQuantumProblem23.hasSICPOVM_56)

## Reduction and accepted work

The selected conditional route is [R1](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/reductions/OpenQuantumProblem23.hasSICPOVM_56.R1.lean). Each reduction derives its parent from its hypotheses; the remaining inputs are listed below.

- [OpenQuantumProblem23.hasSICPOVM_56.R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/proofs/OpenQuantumProblem23.hasSICPOVM_56.R1.H2.lean): The finite algebraic conversion from these values to a rank-one Weyl fiducial.

## Remaining Lean goal

**`OpenQuantumProblem23.hasSICPOVM_56.R1.H1`** — [declaration 943952](https://wiki.lefttosolve.com/api/decl/943952).

Existence of the finite array with the restricted convolution and common Galois flip.

```lean
let e := fun (t : ZMod 56) => ZMod.stdAddChar t let q := fun (i j : ZMod 56) => e (i^2 - i*j + j^2) let u : ℝ := (55 + Real.sqrt 3021) / 2 ∃ (F : ZMod 56 → ZMod 56 → ℂ) (τ : ℂ →+* ℂ), F 0 0 = ((Real.sqrt u : ℂ) ^ 3) ∧ (∀ i j, (i, j) ≠ (0, 0) → F i j * F (-i) (-j) = (q i j)⁻¹) ∧ (∀ r s, (56 : ℂ)⁻¹ * ∑ i, ∑ j, F i j * F (r-i) (s-j) * q i j * e (-i*r+j*(r-s)) = (Real.sqrt 53 : ℂ) * F r s + if (r,s) = (0,0) then 56 else 0) ∧ (∀ i j, (i,j) ≠ (0,0) → ‖τ (F i j)‖ = 1)
```

## Proof lead

Construct F in an explicit algebraic number field and verify the twisted convolution identities coefficientwise. The field embedding τ must also give unit norm at every nonzero index; numerical SIC coordinates alone cannot certify these exact identities. This is an unverified research lead; no computation or Lean proof was run for this dossier.

## Verification

Checked 2026-12-07 against wiki index `b5e5328b95fd573da1ae6e0464c7d6c0395b071f`. The wiki reported no existing dossier, and the repository destination was absent before writing. Upstream `main` revision `1e99b5a3aec37484f26b0f846707cc3bc7f14151` has no file at `proofs/OpenQuantumProblem23.hasSICPOVM_56.lean`, `proofs/OpenQuantumProblem23.hasSICPOVM_56.R1.H1.lean`. Evidence comprises the cached problem/declaration records, pinned reduction links, and the complete upstream proof-tree listing; full Lean source bodies were not downloaded or compiled. Pending submissions and desk availability were not checked. [Frontier](https://wiki.lefttosolve.com/api/frontier/OpenQuantumProblem23.hasSICPOVM_56)
