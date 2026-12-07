# Open Quantum Problem 23: SIC-POVMs — hasSICPOVM 58

**Left to Solve ID** `OpenQuantumProblem23.hasSICPOVM_58`

Benchmark open subproblem: existence of a SIC-POVM in dimension $58$. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/OpenQuantumProblems/23.lean#L324) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/OpenQuantumProblem23.hasSICPOVM_58)

## Reduction and accepted work

The selected reduction chain derives the root from the open inputs listed below; its theorem is conditional on those inputs. [R2](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/reductions/OpenQuantumProblem23.hasSICPOVM_58.R2.lean)

The selected route lists its open inputs below.

## Remaining Lean goal

- `OpenQuantumProblem23.hasSICPOVM_58.R2.H1` · [Lean declaration 944021](https://wiki.lefttosolve.com/api/decl/944021).

```lean
pentagon boundary
```
- `OpenQuantumProblem23.hasSICPOVM_58.R2.H2` · [Lean declaration 944022](https://wiki.lefttosolve.com/api/decl/944022).

```lean
∀ x, boundary (rotate x) = boundary x
```
- `OpenQuantumProblem23.hasSICPOVM_58.R2.H3` · [Lean declaration 944023](https://wiki.lefttosolve.com/api/decl/944023).

```lean
∃ τ : ℂ →+* ℂ, ∀ a b : R, (a,b) ≠ 0 → ‖τ (boundary ((a,b),0))‖ = 1
```

## Proof lead

Unfold the boundary map and verify the pentagon relation and rotation invariance as separate algebraic identities. For the automorphism leaf, identify the exact embedded coefficient field and prove a compatible complex embedding sends every nonzero boundary value to the unit circle; arbitrary automorphisms need not preserve norms. No new computation or Lean check was run for this dossier. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `11f4e7370d10c88084285a0edf6fa6345e013807`. The wiki reported no existing dossier. Upstream revision `17b53fc6e6af43569512a7bbb03f2e8452a7e810` has no file at `proofs/OpenQuantumProblem23.hasSICPOVM_58.lean`, `proofs/OpenQuantumProblem23.hasSICPOVM_58.R2.H1.lean`, `proofs/OpenQuantumProblem23.hasSICPOVM_58.R2.H2.lean`, `proofs/OpenQuantumProblem23.hasSICPOVM_58.R2.H3.lean`. The checks cover the indexed declarations and exact proof paths. Full Lean sources were not downloaded; the pinned wiki declaration records supply the goal and accepted-hypothesis evidence. Pending submissions and desk availability were not checked. [Wiki record](https://wiki.lefttosolve.com/api/problem/OpenQuantumProblem23.hasSICPOVM_58)
