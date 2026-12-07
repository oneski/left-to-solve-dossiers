# Open Quantum Problem 35: existence of absolutely maximally entangled pure states — ame 11 6 open

**Left to Solve ID** `OpenQuantumProblem35.ame_11_6_open`

Construct an absolutely maximally entangled state on eleven six-level systems. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/OpenQuantumProblems/35.lean#L887) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/OpenQuantumProblem35.ame_11_6_open)

The catalogue root is:

```lean
theorem ame_11_6_open :
    ExistsAME 11 6
```

## Reduction and accepted work

The frontier combines the following conditional reductions. [R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/OpenQuantumProblem35.ame_11_6_open.R1.lean)

Accepted proof files on this route include [R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/OpenQuantumProblem35.ame_11_6_open.R1.H2.lean).

The indexed accepted contributions are:

- [OpenQuantumProblem35.ame_11_6_open.R1.H2 ](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/OpenQuantumProblem35.ame_11_6_open.R1.H2.lean#L278-L289) establishes `Prop := ∀ (n d m : ℕ) (hd : 2 ≤ d) (hm : m ≤ n) (ψ : StateVector n d), IsNormalized ψ → (∀ (a b : Config m d), (∃ i : Fin m, (a i).1 ≠ 0 ∨ (b i).1 ≠ 0) → ∑ x : Config n d, star (ψ x) * (∏ i : Fin m, Complex.exp (2 * Real.pi * Complex.I * (((b i).1 * (x (leftIndex hm i)).1 : ℕ) : ℂ) / (d : ℂ))) * ψ (fun j => if hj : j.1 < m then ⟨((x j).1 + (a ⟨j.1, hj⟩).1) % d, Nat.mod_lt _ (by omega)⟩ else x j) = 0) → HasMaximallyMixedFirstReduction (n := n) (d := d) m hm ψ`.

## Remaining Lean goal

- `OpenQuantumProblem35.ame_11_6_open.R1.H1` · [Lean declaration 944147](https://wiki.lefttosolve.com/api/decl/944147).

```lean
∃ ψ : StateVector 11 6, IsNormalized ψ ∧ ∀ (a b : Config 11 6), let wt := (Finset.univ.filter fun j : Fin 11 => (a j).1 ≠ 0 ∨ (b j).1 ≠ 0).card 1 ≤ wt → wt ≤ 5 → ∑ x : Config 11 6, star (ψ x) * (∏ j : Fin 11, Complex.exp (2 * Real.pi * Complex.I * (((b j).1 * (x j).1 : ℕ) : ℂ) / (6 : ℂ))) * ψ (fun j => ⟨((x j).1 + (a j).1) % 6, Nat.mod_lt _ (by decide)⟩) = 0
```

## Proof lead

Seek an explicit complex amplitude tensor and prove normalization plus vanishing Weyl correlations for weights one through five. Stabilizer or orthogonal-array constructions can supply certificates only after checking the composite local dimension six; a construction valid over a field of size six cannot be assumed. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/OpenQuantumProblem35.ame_11_6_open.lean`, `proofs/OpenQuantumProblem35.ame_11_6_open.R1.H1.lean`. Source evidence is the pinned declaration records and indexed accepted signatures above; full source bodies were not downloaded. The main check used the shared recursive proof-tree snapshot and exact proof paths. No candidate reuse proof was submitted or checked with `oma.sh check`; no computation or Lean verification was performed for the proposed leads. Pending submissions and desk availability were not checked. [Frontier](https://wiki.lefttosolve.com/api/frontier/OpenQuantumProblem35.ame_11_6_open)
