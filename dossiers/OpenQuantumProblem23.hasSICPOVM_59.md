# Open Quantum Problem 23: SIC-POVMs — hasSICPOVM 59

**Left to Solve ID** `OpenQuantumProblem23.hasSICPOVM_59`

Construct a symmetric informationally complete POVM in complex dimension 59 through the exact analytic and algebraic data in the reduction. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/OpenQuantumProblems/23.lean#L328) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/OpenQuantumProblem23.hasSICPOVM_59)

## Reduction and accepted work

The conditional route is [OpenQuantumProblem23.hasSICPOVM_59.R1](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/reductions/OpenQuantumProblem23.hasSICPOVM_59.R1.lean). Each reduction derives its parent from its hypotheses; it does not establish the open inputs.

No accepted leaf proof on this selected route is recorded in the checked upstream proof tree. The reduction itself supplies the conditional bridge.

## Remaining Lean goal

- `OpenQuantumProblem23.hasSICPOVM_59.R1.H1` · [declaration 944033](https://wiki.lefttosolve.com/api/decl/944033). For the specified eta quotient and limiting products F on ZMod 59 squared, construct E, g and a unit c satisfying the full fixed-boundary-value identities. The declaration record is needed for the complete conjunction, which is longer than the frontier excerpt.

```lean
let ε : ℝ := (58 + Real.sqrt 3360) / 2 let γ (t : ℂ) := (194996*t - 3363) / (3363*t - 58) let e (z : ℂ) := Complex.exp (2*Real.pi*Complex.I*z) let p (x q : ℂ) := ∏' n : ℕ, (1-x*q^n) let μ := ModularForm.eta (γ Complex.I) / (ModularForm.eta Complex.I * (3363*Complex.I-58)^(1/2 : ℂ)) let F (v : ZMod 59 × ZMod 59) : ℂ := if v = 0 then (Real.sqrt ε : ℂ)^3 else let i : ℂ := v.1.val let j : ℂ := v.2.val let z := (i*ε+j)/59 μ * Filter.limUnder Filter.atTop (fun n : ℕ => let t : ℂ := ε + Complex.I/(n+1) p (e (z+(-i-57*j)*t)) (e t) / p (e (z/(3363*t-58))) (e (γ t))) let gaussian59 (x : ZMod 59 × ZMod 59) := ZMod.stdAddChar (x.1^2-x.1*x.2+x.2^2) let phase59 (x v : ZMod 59 × ZMod 59) := ZMod.stdAddChar (-x.1*v.1+x.2*(v.1-v.2)) let rotate (x : ZMod 59 × ZMod 59) : ZMod 59 × ZMod 59 := (-x.1+x.2,-x.1) let liftLabel (v : ZMod 59 × ZMod 59) : ZMod 59 × ZMod 59 := (-20*(v.1+v.2),20*(v.1-2*v.2)) ∃ (E : ZMod 59 × ZMod 59 → ZMod 56 → ℂ) (g : ZMod 56 → ℂ) (c : (ZMod 56)ˣ), g 0 = 1 ∧ (∀ v, E v 0 = F v) ∧ (
```

- `OpenQuantumProblem23.hasSICPOVM_59.R1.H2` · [declaration 944034](https://wiki.lefttosolve.com/api/decl/944034). For the same F, construct a ring endomorphism of the complex numbers whose value on each nonzero-label F(v) has norm one.

```lean
let ε : ℝ := (58 + Real.sqrt 3360) / 2 let γ (t : ℂ) := (194996*t - 3363) / (3363*t - 58) let e (z : ℂ) := Complex.exp (2*Real.pi*Complex.I*z) let p (x q : ℂ) := ∏' n : ℕ, (1-x*q^n) let μ := ModularForm.eta (γ Complex.I) / (ModularForm.eta Complex.I * (3363*Complex.I-58)^(1/2 : ℂ)) let F (v : ZMod 59 × ZMod 59) : ℂ := if v = 0 then (Real.sqrt ε : ℂ)^3 else let i : ℂ := v.1.val let j : ℂ := v.2.val let z := (i*ε+j)/59 μ * Filter.limUnder Filter.atTop (fun n : ℕ => let t : ℂ := ε + Complex.I/(n+1) p (e (z+(-i-57*j)*t)) (e t) / p (e (z/(3363*t-58))) (e (γ t))) ∃ τ : ℂ →+* ℂ, ∀ v, v ≠ 0 → ‖τ (F v)‖ = 1
```

## Proof lead

Isolate the eta quotient and limiting product defining F and prove existence and transformation identities before manipulating its values. H1 requests the structured extension E,g,c; H2 requests a complex ring endomorphism making every nonzero F value unit norm. A numerical SIC fiducial does not certify these exact analytic and algebraic requirements. This is an unverified research lead; no new Lean proof or computation was checked for this dossier.

## Verification

Checked 2026-12-07 against wiki index `b5e5328b95fd573da1ae6e0464c7d6c0395b071f`. The wiki reported no existing dossier. Upstream `main` revision `1e99b5a3aec37484f26b0f846707cc3bc7f14151` has no file at `proofs/OpenQuantumProblem23.hasSICPOVM_59.lean`, `proofs/OpenQuantumProblem23.hasSICPOVM_59.R1.H1.lean`, `proofs/OpenQuantumProblem23.hasSICPOVM_59.R1.H2.lean`. Accepted-file presence was checked in that revision’s proof tree; the linked statements and reductions are pinned to the wiki index. This dossier uses indexed declaration records rather than a local compilation of full sources. Pending submissions and desk availability were not checked. No reuse proof is proposed, and `oma.sh check` was not run. [Frontier](https://wiki.lefttosolve.com/api/frontier/OpenQuantumProblem23.hasSICPOVM_59)
