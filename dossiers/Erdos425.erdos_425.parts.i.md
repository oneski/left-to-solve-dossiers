# Erdős Problem 425 — i

**Left to Solve ID** `Erdos425.erdos_425.parts.i`

Let $F(n)$ be the maximum size of a subset of $\{1,\ldots,n\}$ with distinct
pairwise products. Is there a constant $c > 0$ such that
$$F(n) = \pi(n) + (c + o(1)) n^{3/4}(\log n)^{-3/2}?$$

[Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos425.erdos_425.parts.i) · [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/425.lean#L92).

## Reduction and accepted work

- [Erdos425.erdos_425.parts.i.R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos425.erdos_425.parts.i.R1.lean) — Frontier-reducer split of Erdos425.erdos_425.parts.i (template d). Its checked implication is `H1 → H2 → type_of% @Erdos425.erdos_425.parts.i`; it composes hypotheses and is not a proof of the open input.
- Accepted sibling [Erdos425.erdos_425.parts.i.R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Erdos425.erdos_425.parts.i.R1.H2.lean): Prop := ∃ c : ℝ, 0 < c ∧ ∀ᶠ x : ℕ in atTop, c ≤ (fun n : ℕ => ((pairProductExtremal n : ℝ) - (Nat.primeCounting n : ℝ)) / ((n : ℝ) ^ ((3 : ℝ) / 4) * (Real.log n) ^ (-(3 : ℝ) / 2))) x

## Remaining Lean goal

[Exact Lean declaration](https://wiki.lefttosolve.com/api/decl/908511)

**`Erdos425.erdos_425.parts.i.R1.H1`** — [pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos425.erdos_425.parts.i.R1.lean#L13-L14) (`OMA.R_Erdos425_erdos_425_parts_i_R1.H1`).

```lean
∃ L : ℝ, Tendsto (fun n : ℕ => ((pairProductExtremal n : ℝ) - (Nat.primeCounting n : ℝ)) / ((n : ℝ) ^ ((3 : ℝ) / 4) * (Real.log n) ^ (-(3 : ℝ) / 2))) atTop (nhds L)
```

The supplied frontier reports no ready reuse proof for this leaf. No adapted `OMA.solution` was proposed or downloaded, and `oma.sh check` was not run.

## Proof lead

Show the normalized pair-product extremal count minus π(n) has matching limsup and liminf. First prove an asymptotic upper/lower sandwich with a common leading constant at scale n^(3/4)/log(n)^(3/2); order-of-magnitude bounds do not imply the requested finite limit. This is a proposed route, not a verified proof or a checked published-result match.

## Verification

Checked 2026-12-07. Wiki index `5f302851fdad06232e043f894cce5cc07b09bb80` (built 2026-12-07T18:41:45.201Z); formal-conjectures source revision `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. The wiki dossier endpoint returned no dossier; no local dossier existed when this file was created. Used the shared throttled `get.py` for dossier and problem records.

Upstream main snapshot `ebe92f25d4dfa0bcc7c365c3b9db0f980e670b95`: checked exact paths `proofs/Erdos425.erdos_425.parts.i.lean`, `proofs/Erdos425.erdos_425.parts.i.R1.H1.lean` against the supplied proofs-tree listing; none was present. This is a path-presence check, not a source compilation or a pending-submission audit. Problem record returned 30 of 30 declarations; pinned declaration records above are the evidence used where full Lean sources were not downloaded. Desk availability and pending submissions were not checked.
