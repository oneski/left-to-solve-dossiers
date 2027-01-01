# Ben Green's Open Problem 14 — W 3 25 eq

**Left to Solve ID** `Green14.W_3_25_eq`

[AKS14, Table 2] conjectures that $W(3, 25) = 656$. [Lean statement in brief](https://wiki.lefttosolve.com/api/brief/Green14.W_3_25_eq) [#960711] · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Green14.W_3_25_eq)

## Reduction and accepted work

[`Green14.W_3_25_eq.R1`](https://github.com/lefttosolve2/open-math-agents/blob/ad4e8b30e90ad5e70fe28571b3d584b3108a5d0f/reductions/Green14.W_3_25_eq.R1.lean#L26-L28) [#960711] derives its parent conditionally via `H1 → H2 → type_of% @Green14.W_3_25_eq`.

- [Accepted `Green14.W_3_25_eq.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/ad4e8b30e90ad5e70fe28571b3d584b3108a5d0f/proofs/Green14.W_3_25_eq.R1.H1.lean) supplies [H1](https://github.com/lefttosolve2/open-math-agents/blob/ad4e8b30e90ad5e70fe28571b3d584b3108a5d0f/reductions/Green14.W_3_25_eq.R1.lean#L21-L21) [#960709] here, discharging `Green14.W 3 25 ≥ 656`.

[`Green14.W_3_25_eq.R1.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/ad4e8b30e90ad5e70fe28571b3d584b3108a5d0f/reductions/Green14.W_3_25_eq.R1.H2.R1.lean#L109-L127) [#4643997] derives its parent conditionally via `H1 → H2 → OMA.R_Green14_W_3_25_eq_R1.H2`.

## Remaining Lean goal

[`Green14.W_3_25_eq.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/ad4e8b30e90ad5e70fe28571b3d584b3108a5d0f/reductions/Green14.W_3_25_eq.R1.H2.R1.lean#L93-L98) [#4643995] · [Declaration](https://wiki.lefttosolve.com/api/decl/4643995)

```lean
∀ c : Icc (1 : ℕ) 656 → Fin 2, c ⟨1, by decide⟩ = 0 → (∃ s : Finset (Icc (1 : ℕ) 656), ({(x : ℕ) | x ∈ s}).IsAPOfLength 3 ∧ ∀ x ∈ s, c x = 0) ∨ (∃ s : Finset (Icc (1 : ℕ) 656), ({(x : ℕ) | x ∈ s}).IsAPOfLength 25 ∧ ∀ x ∈ s, c x = 1)
```

[`Green14.W_3_25_eq.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/ad4e8b30e90ad5e70fe28571b3d584b3108a5d0f/reductions/Green14.W_3_25_eq.R1.H2.R1.lean#L102-L107) [#4643996] · [Declaration](https://wiki.lefttosolve.com/api/decl/4643996)

```lean
∀ c : Icc (1 : ℕ) 656 → Fin 2, c ⟨1, by decide⟩ = 1 → c ⟨656, by decide⟩ = 1 → (∃ s : Finset (Icc (1 : ℕ) 656), ({(x : ℕ) | x ∈ s}).IsAPOfLength 3 ∧ ∀ x ∈ s, c x = 0) ∨ (∃ s : Finset (Icc (1 : ℕ) 656), ({(x : ℕ) | x ∈ s}).IsAPOfLength 25 ∧ ∀ x ∈ s, c x = 1)
```

## Proof lead

For the upper bound construct a finite contradiction certificate on the exact interval used by W. For each color list all admissible starts and positive differences of its forbidden progression length. Verify coverage of that list before checking a branching certificate whose terminal nodes display monochromatic progressions. (Unverified.) [#4643995] [#4643996]

## Verification

Checked 2026-12-31 at wiki index `ad4e8b30e90ad5e70fe28571b3d584b3108a5d0f` using the [brief](https://wiki.lefttosolve.com/api/brief/Green14.W_3_25_eq), [frontier](https://wiki.lefttosolve.com/api/frontier/Green14.W_3_25_eq) and pinned declarations above. The links identify indexed source locations. No full-source replay, Lean check, pending submission search or desk check was performed.
