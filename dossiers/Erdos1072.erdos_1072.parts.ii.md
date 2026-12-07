# Erdős Problem 1072 — ii

**Left to Solve ID** `Erdos1072.erdos_1072.parts.ii`

Is it true that $f(p)/p \to 0$ for $p \to \infty$ in a density 1 subset of the primes?

[Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos1072.erdos_1072.parts.ii) · [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/1072.lean#L43).

## Reduction and accepted work

- [Erdos1072.erdos_1072.parts.ii.R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos1072.erdos_1072.parts.ii.R1.lean) — Relative-Prime-Density-1 Diagonalization Reduction of Erdős Problem 1072 (Part ii). Its checked implication is `H1 → H2 → type_of% @Erdos1072.erdos_1072.parts.ii`; it composes hypotheses and is not a proof of the open input.
- Accepted sibling [Erdos1072.erdos_1072.parts.ii.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Erdos1072.erdos_1072.parts.ii.R1.H1.lean): Pure-`ℕ` relative-prime-density diagonalization bridge: relative-density-0 bounds on every
exceptional prime set `{p < N | p.Prime ∧ p < K * f p}` imply `Erdos1072.erdos_1072.parts.ii`.

## Remaining Lean goal

[Exact Lean declaration](https://wiki.lefttosolve.com/api/decl/879884)

**`Erdos1072.erdos_1072.parts.ii.R1.H2`** — [pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos1072.erdos_1072.parts.ii.R1.lean#L37-L40) (`OMA.R_Erdos1072_erdos_1072_parts_ii_R1.H2`).

Pure-`ℕ` exceptional-prime relative-density-zero core: for all `K, D ≥ 1`, for all
sufficiently large `N`, `D * #{p < N | p.Prime ∧ p < K * f p} ≤ #{p < N | p.Prime}`.

```lean
∀ K D : ℕ, 1 ≤ K → 1 ≤ D → ∃ N0 : ℕ, ∀ N : ℕ, N0 ≤ N → D * ((Finset.range N).filter (fun p => p.Prime ∧ p < K * Erdos1072.f p)).card ≤ ((Finset.range N).filter Nat.Prime).card
```

The supplied frontier reports no ready reuse proof for this leaf. No adapted `OMA.solution` was proposed or downloaded, and `oma.sh check` was not run.

## Proof lead

Prove that the prime-counting density of primes satisfying p<K*f(p) tends to zero, then extract N0 for each integer D. First unfold Erdos1072.f and identify the exact prime-gap or divisor statistic being averaged; the denominator is the full prime count, not all integers. This is a proposed route, not a verified proof or a checked published-result match.

## Verification

Checked 2026-12-07. Wiki index `5f302851fdad06232e043f894cce5cc07b09bb80` (built 2026-12-07T18:41:45.201Z); formal-conjectures source revision `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. The wiki dossier endpoint returned no dossier; no local dossier existed when this file was created. Used the shared throttled `get.py` for dossier and problem records.

Upstream main snapshot `ebe92f25d4dfa0bcc7c365c3b9db0f980e670b95`: checked exact paths `proofs/Erdos1072.erdos_1072.parts.ii.lean`, `proofs/Erdos1072.erdos_1072.parts.ii.R1.H2.lean` against the supplied proofs-tree listing; none was present. This is a path-presence check, not a source compilation or a pending-submission audit. Problem record returned 22 of 22 declarations; pinned declaration records above are the evidence used where full Lean sources were not downloaded. Desk availability and pending submissions were not checked.
