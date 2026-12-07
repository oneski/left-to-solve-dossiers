# Elekes–Szabó conjecture.

**Left to Solve ID** `Green69.green_69.variants.elekes_szabo`

**Elekes–Szabó conjecture.** If a set $H$ of points in the plane has at least $c|H|^2$ triple
lines (lines containing at least three points of $H$), then ten or more points of $H$ lie on a
(possibly degenerate) cubic, provided that $|H| > n_0(c)$ [ES13, Conjecture 2.1].

[Wiki problem](https://wiki.lefttosolve.com/api/problem/Green69.green_69.variants.elekes_szabo) · [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/GreensOpenProblems/69.lean#L105).

## Reduction and accepted work

- [Green69.green_69.variants.elekes_szabo.R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Green69.green_69.variants.elekes_szabo.R1.lean). Its checked implication is `H1 → H2 → type_of% @Green69.green_69.variants.elekes_szabo`; it composes hypotheses and is not a proof of the open input.
- [Green69.green_69.variants.elekes_szabo.R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Green69.green_69.variants.elekes_szabo.R1.H2.R1.lean). Its checked implication is `H1 → H2 → OMA.R_Green69_green_69_variants_elekes_szabo_R1.H2`; it composes hypotheses and is not a proof of the open input.
- Accepted sibling [Green69.green_69.variants.elekes_szabo.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Green69.green_69.variants.elekes_szabo.R1.H1.lean): The conjecture for point sets on an algebraic curve of bounded degree.
- Accepted sibling [Green69.green_69.variants.elekes_szabo.R1.H2.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Green69.green_69.variants.elekes_szabo.R1.H2.R1.H1.lean): Dense range: at least 4 n^2 / 25 triple lines and no four collinear points.

## Remaining Lean goal

[Exact Lean declaration](https://wiki.lefttosolve.com/api/decl/929611)

**`Green69.green_69.variants.elekes_szabo.R1.H2.R1.H2`** — [pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Green69.green_69.variants.elekes_szabo.R1.H2.R1.lean#L47-L64) (`OMA.R_Green69_green_69_variants_elekes_szabo_R1_H2_R1.H2`).

The general position case for densities below 4/25.

```lean
∀ c : ℝ, 0 < c → c < 4 / 25 → ∃ d : ℕ, ∃ c' : ℝ, 0 < c' ∧ ∀ m : ℕ, ∃ n₀ : ℕ, ∀ A : Finset (ℝ × ℝ), n₀ < #A → AtMostOnLine 3 A → (∀ T ⊆ A, #T = 7 → ∀ F : MvPolynomial (Fin 2) ℝ, F ≠ 0 → F.totalDegree ≤ 2 → ∃ a ∈ T, MvPolynomial.eval ![a.1, a.2] F ≠ 0) → (∀ T ⊆ A, #T = 9 → ∀ F G : MvPolynomial (Fin 2) ℝ, F.totalDegree ≤ 3 → G.totalDegree ≤ 3 → (∀ a ∈ T, MvPolynomial.eval ![a.1, a.2] F = 0) → (∀ a ∈ T, MvPolynomial.eval ![a.1, a.2] G = 0) → ∃ a b : ℝ, (a ≠ 0 ∨ b ≠ 0) ∧ a • F + b • G = 0) → (∀ B ⊆ A, m ≤ #B → (∃ F : MvPolynomial (Fin 2) ℝ, F ≠ 0 ∧ F.totalDegree ≤ d ∧ ∀ a ∈ B, MvPolynomial.eval ![a.1, a.2] F = 0) → ((tripleLines B).ncard : ℝ) < c' * (#B : ℝ) ^ 2) → c * (#A : ℝ) ^ 2 ≤ (tripleLines A).ncard → (∀ p ∈ A, c * (#A : ℝ) ≤ ({L ∈ tripleLines A | p ∈ L} : Set (AffineSubspace ℝ (ℝ × ℝ))).ncard) → ∃ S ⊆ A, #S = 10 ∧ OnCubic S
```

The supplied frontier reports no ready reuse proof for this leaf. No adapted `OMA.solution` was proposed or downloaded, and `oma.sh check` was not run.

## Proof lead

Prove a quantitative incidence increment forcing ten points onto one cubic under the stated seven-point conic and nine-point cubic-independence exclusions. First translate polynomial evaluation into a rank statement on degree-three monomials; the density and per-point triple-line assumptions must both be used. This is a proposed route, not a verified proof or a checked published-result match.

## Verification

Checked 2026-12-07. Wiki index `5f302851fdad06232e043f894cce5cc07b09bb80` (built 2026-12-07T18:41:45.201Z); formal-conjectures source revision `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. The wiki dossier endpoint returned no dossier; no local dossier existed when this file was created. Used the shared throttled `get.py` for dossier and problem records.

Upstream main snapshot `ebe92f25d4dfa0bcc7c365c3b9db0f980e670b95`: checked exact paths `proofs/Green69.green_69.variants.elekes_szabo.lean`, `proofs/Green69.green_69.variants.elekes_szabo.R1.H2.R1.H2.lean` against the supplied proofs-tree listing; none was present. This is a path-presence check, not a source compilation or a pending-submission audit. Problem record returned 100 of 119 declarations; pinned declaration records above are the evidence used where full Lean sources were not downloaded. Desk availability and pending submissions were not checked.
