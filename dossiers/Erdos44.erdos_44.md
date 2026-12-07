# Erdős Problem 44

**Left to Solve ID** `Erdos44.erdos_44`

**Erdős Problem 44:** Let N ≥ 1 and `A ⊆ {1,…,N}` be a Sidon set. Is it true that, for any ε > 0,
there exist M = M(ε) and `B ⊆ {N+1,…,M}` such that `A ∪ B ⊆ {1,…,M}` is a Sidon set
of size at least `(1−ε)M^{1/2}`?

[Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos44.erdos_44) · [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/44.lean#L92).

## Reduction and accepted work

- [Erdos44.erdos_44.R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos44.erdos_44.R1.lean). Its checked implication is `H1 → H2 → type_of% @Erdos44.erdos_44`; it composes hypotheses and is not a proof of the open input.
- [Erdos44.erdos_44.R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos44.erdos_44.R1.H2.R1.lean). Its checked implication is `H1 → H2 → OMA.R_Erdos44_erdos_44_R1.H2`; it composes hypotheses and is not a proof of the open input.
- Accepted sibling [Erdos44.erdos_44.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Erdos44.erdos_44.R1.H1.lean): Three prescribed points in arbitrarily large near-extremal Sidon sets.
- Accepted sibling [Erdos44.erdos_44.R1.H2.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Erdos44.erdos_44.R1.H2.R1.H1.lean): Convert a family of squared bounds to an arbitrary real loss parameter.

## Remaining Lean goal

[Exact Lean declaration](https://wiki.lefttosolve.com/api/decl/908838)

**`Erdos44.erdos_44.R1.H2.R1.H2`** — [pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos44.erdos_44.R1.H2.R1.lean#L7-L14) (`OMA.R_Erdos44_erdos_44_R1_H2_R1.H2`).

Uniform integer inequalities for arbitrarily large Sidon extensions.

```lean
∀ (A : Finset ℕ) (t : ℕ), 0 ∉ A → 3 ≤ A.card → (∀ a ∈ A, a < t) → IsSidon ((insert t A : Finset ℕ) : Set ℕ) → (∀ δ : ℝ, 0 < δ → ∀ L : ℕ, ∃ M ≥ L, ∃ S : Finset ℕ, S ⊆ Icc 1 M ∧ A ⊆ S ∧ IsSidon (S : Set ℕ) ∧ (1 - δ) * Real.sqrt M ≤ S.card) → ∀ m : ℕ, 1 ≤ m → ∀ L : ℕ, ∃ M ≥ L, ∃ S : Finset ℕ, S ⊆ Icc 1 M ∧ A ⊆ S ∧ IsSidon (S : Set ℕ) ∧ (m - 1)^2 * M ≤ (m * S.card)^2 ∧ ∀ a ∈ S, ∀ b ∈ S, ∀ c ∈ S, t + a ≠ b + c
```

The supplied frontier reports no ready reuse proof for this leaf. No adapted `OMA.solution` was proposed or downloaded, and `oma.sh check` was not run.

## Proof lead

Develop a Sidon extension lemma removing the forbidden equations t+a=b+c while retaining asymptotically full square-root density and containing A. Quantify the loss from deletion and then choose δ in terms of m to obtain the squared integer inequality. Preserving A is essential. This is a proposed route, not a verified proof or a checked published-result match.

## Verification

Checked 2026-12-07. Wiki index `5f302851fdad06232e043f894cce5cc07b09bb80` (built 2026-12-07T18:41:45.201Z); formal-conjectures source revision `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. The wiki dossier endpoint returned no dossier; no local dossier existed when this file was created. Used the shared throttled `get.py` for dossier and problem records.

Upstream main snapshot `ebe92f25d4dfa0bcc7c365c3b9db0f980e670b95`: checked exact paths `proofs/Erdos44.erdos_44.lean`, `proofs/Erdos44.erdos_44.R1.H2.R1.H2.lean` against the supplied proofs-tree listing; none was present. This is a path-presence check, not a source compilation or a pending-submission audit. Problem record returned 100 of 250 declarations; pinned declaration records above are the evidence used where full Lean sources were not downloaded. Desk availability and pending submissions were not checked.
