# Open Quantum Problem 23: SIC-POVMs — hasSICPOVM 75

**Left to Solve ID** `OpenQuantumProblem23.hasSICPOVM_75`

Construct the algebraic and phase data required for a SIC-POVM in dimension 75. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/OpenQuantumProblems/23.lean#L360) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/OpenQuantumProblem23.hasSICPOVM_75)

## Reduction and accepted work

The selected conditional route reduces the root to the exact open inputs below; accepted sibling proofs, where listed, discharge only their own hypotheses. [H2 declaration](https://wiki.lefttosolve.com/api/decl/944112): The finite algebraic conversion from these values to a rank-one Weyl fiducial. [R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/OpenQuantumProblem23.hasSICPOVM_75.R1.lean)

Accepted proof files on this route include [R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/OpenQuantumProblem23.hasSICPOVM_75.R1.H2.lean).

## Remaining Lean goal

Construct complex data F indexed by two copies of ZMod 75 and a complex ring endomorphism τ. Require the specified value at (0,0), quadratic-phase inverse products off the origin, the full character-weighted convolution identity, and unit norms of τ(F i j) off the origin. All constants and phase conventions are fixed by the linked declaration.

- `OpenQuantumProblem23.hasSICPOVM_75.R1.H1` · [Lean declaration 944111](https://wiki.lefttosolve.com/api/decl/944111).

```lean
let e := fun (t : ZMod 75) => ZMod.stdAddChar t let q := fun (i j : ZMod 75) => e (i^2 - i*j + j^2) let u : ℝ := (74 + Real.sqrt 5472) / 2 ∃ (F : ZMod 75 → ZMod 75 → ℂ) (τ : ℂ →+* ℂ), F 0 0 = ((Real.sqrt u : ℂ) ^ 3) ∧ (∀ i j, (i, j) ≠ (0, 0) → F i j * F (-i) (-j) = (q i j)⁻¹) ∧ (∀ r s, (75 : ℂ)⁻¹ * ∑ i, ∑ j, F i j * F (r-i) (s-j) * q i j * e (-i*r+j*(r-s)) = (Real.sqrt 72 : ℂ) * F r s + if (r,s) = (0,0) then 75 else 0) ∧ (∀ i j, (i,j) ≠ (0,0) → ‖τ (F i j)‖ = 1)
```

## Proof lead

Seek an exact algebraic certificate for F and a field automorphism τ, rather than floating-point phases. Verify the 75² convolution equations using character orthogonality and the specified quadratic phase q; separately certify norm one after τ. The special value F 0 0 and the sqrt(72) coefficient must match this declaration exactly. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/OpenQuantumProblem23.hasSICPOVM_75.lean`, `proofs/OpenQuantumProblem23.hasSICPOVM_75.R1.H1.lean`. Full Lean source bodies were not downloaded or compiled for this dossier; the pinned indexed declaration records supply the goal and accepted-input evidence. No computation or proposed proof was checked by Lean, and no reuse candidate was submitted to oma.sh check. Pending submissions and desk availability were not checked. The upstream check covers only the exact proof paths, not an exhaustive search for overlapping work. [Frontier](https://wiki.lefttosolve.com/api/frontier/OpenQuantumProblem23.hasSICPOVM_75)
