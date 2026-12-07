# Erdős Problem 626 — ii

**Left to Solve ID** `Erdos626.erdos_626.parts.ii`

Let $h^{(m)}(n)$ be the maximal chromatic number of a graph on $n$ vertices with girth $> m$.
Does
$$\lim_{n\to\infty}\frac{\log h^{(m)}(n)}{\log n}$$
exist, and what is its value? The value is asked for in
`Erdos626.erdos_626.variants.h_odd_conjecture` and `Erdos626.erdos_626.variants.h_even_conjecture`.

[Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos626.erdos_626.parts.ii) · [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/626.lean#L124).

## Reduction and accepted work

- [Erdos626.erdos_626.parts.ii.R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos626.erdos_626.parts.ii.R1.lean). Its checked implication is `H1 → H2 → type_of% @Erdos626.erdos_626.parts.ii`; it composes hypotheses and is not a proof of the open input.
- Accepted sibling [Erdos626.erdos_626.parts.ii.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Erdos626.erdos_626.parts.ii.R1.H1.lean): Prop := ( ∀ m : ℕ, 3 ≤ m → ∃ L : ℝ, ∀ ε : ℝ, 0 < ε → ∃ N : ℕ, ∀ n : ℕ, N ≤ n → (∀ G : SimpleGraph (Fin n), (m : ℕ∞) < G.egirth → ∃ f : Fin n → Fin ⌊(n : ℝ) ^ (L + ε)⌋₊, ∀ u v : Fin n, G.Adj u v → f u ≠ f v) ∧ (∃ G : SimpleGraph (Fin n), (m : ℕ∞) < G.egirth ∧ ∀ k : ℕ, (k : ℝ) < (n : ℝ) ^ (L - ε) → ¬ ∃ f : Fin n → Fin k, ∀ u v : Fin n, G.Adj u v → f u ≠ f v) ) → ∀ m : ℕ, ∃ L : ℝ, Tendsto (fun n : ℕ ↦ Real.log (Erdos626.h m n : ℝ) / Real.log n) atTop (𝓝 L)

## Remaining Lean goal

[Exact Lean declaration](https://wiki.lefttosolve.com/api/decl/912597)

**`Erdos626.erdos_626.parts.ii.R1.H2`** — [pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos626.erdos_626.parts.ii.R1.lean#L24-L30) (`OMA.R_Erdos626_erdos_626_parts_ii_R1.H2`).

```lean
∀ m : ℕ, 3 ≤ m → ∃ L : ℝ, ∀ ε : ℝ, 0 < ε → ∃ N : ℕ, ∀ n : ℕ, N ≤ n → (∀ G : SimpleGraph (Fin n), (m : ℕ∞) < G.egirth → ∃ f : Fin n → Fin ⌊(n : ℝ) ^ (L + ε)⌋₊, ∀ u v : Fin n, G.Adj u v → f u ≠ f v) ∧ (∃ G : SimpleGraph (Fin n), (m : ℕ∞) < G.egirth ∧ ∀ k : ℕ, (k : ℝ) < (n : ℝ) ^ (L - ε) → ¬ ∃ f : Fin n → Fin k, ∀ u v : Fin n, G.Adj u v → f u ≠ f v)
```

The supplied frontier reports no ready reuse proof for this leaf. No adapted `OMA.solution` was proposed or downloaded, and `oma.sh check` was not run.

## Proof lead

Establish an asymptotic exponent for maximal chromatic number at each fixed girth threshold m, by proving matching upper and lower exponent bounds. First define the extremal function and a submultiplicative or interpolation inequality sufficient for existence of its logarithmic growth limit. This is a proposed route, not a verified proof or a checked published-result match.

## Verification

Checked 2026-12-07. Wiki index `5f302851fdad06232e043f894cce5cc07b09bb80` (built 2026-12-07T18:41:45.201Z); formal-conjectures source revision `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. The wiki dossier endpoint returned no dossier; no local dossier existed when this file was created. Used the shared throttled `get.py` for dossier and problem records.

Upstream main snapshot `ebe92f25d4dfa0bcc7c365c3b9db0f980e670b95`: checked exact paths `proofs/Erdos626.erdos_626.parts.ii.lean`, `proofs/Erdos626.erdos_626.parts.ii.R1.H2.lean` against the supplied proofs-tree listing; none was present. This is a path-presence check, not a source compilation or a pending-submission audit. Problem record returned 9 of 9 declarations; pinned declaration records above are the evidence used where full Lean sources were not downloaded. Desk availability and pending submissions were not checked.
