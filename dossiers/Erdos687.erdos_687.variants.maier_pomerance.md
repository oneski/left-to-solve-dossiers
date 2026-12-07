# Erdős Problem 687 — maier pomerance

**Left to Solve ID** `Erdos687.erdos_687.variants.maier_pomerance`

Maier and Pomerance [MaPo90] conjectured that $Y(x) \ll x(\log x)^{2+o(1)}$ (in this form it is
stated in [FGKMT18]).

[Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos687.erdos_687.variants.maier_pomerance) · [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/687.lean#L219).

## Reduction and accepted work

- [Erdos687.erdos_687.variants.maier_pomerance.R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos687.erdos_687.variants.maier_pomerance.R1.lean) — Splitting the Maier–Pomerance bound for Jacobsthal's function. Its checked implication is `H1 → H2 → type_of% @Erdos687.erdos_687.variants.maier_pomerance`; it composes hypotheses and is not a proof of the open input.
- Accepted sibling [Erdos687.erdos_687.variants.maier_pomerance.R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Erdos687.erdos_687.variants.maier_pomerance.R1.H2.lean): Analytic comparison: any fixed power of `log log x` is eventually dominated
by an arbitrary fixed extra power of `log x`.

## Remaining Lean goal

[Exact Lean declaration](https://wiki.lefttosolve.com/api/decl/915822)

**`Erdos687.erdos_687.variants.maier_pomerance.R1.H1`** — [pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos687.erdos_687.variants.maier_pomerance.R1.lean#L18-L21) (`OMA.R_Erdos687_erdos_687_variants_maier_pomerance_R1.H1`).

A stronger arithmetic estimate: `Y` is bounded by `x log² x (log log x)^C`
for some fixed nonnegative real exponent `C`.

```lean
∃ C : ℝ, 0 ≤ C ∧ (fun x : ℕ ↦ (Y x : ℝ)) =O[atTop] (fun x : ℕ ↦ (x : ℝ) * Real.log x ^ (2 : ℝ) * Real.log (Real.log x) ^ C)
```

The supplied frontier reports no ready reuse proof for this leaf. No adapted `OMA.solution` was proposed or downloaded, and `oma.sh check` was not run.

## Proof lead

Formalize the stronger uniform Jacobsthal bound with a fixed log-log exponent C; the accepted analytic comparison only absorbs that exponent into log(x)^ε. A sieve bound with an exponent depending on x will not suffice. This arithmetic estimate is unverified and should not be inferred from the conjecture's name. This is a proposed route, not a verified proof or a checked published-result match.

## Verification

Checked 2026-12-07. Wiki index `5f302851fdad06232e043f894cce5cc07b09bb80` (built 2026-12-07T18:41:45.201Z); formal-conjectures source revision `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. The wiki dossier endpoint returned no dossier; no local dossier existed when this file was created. Used the shared throttled `get.py` for dossier and problem records.

Upstream main snapshot `ebe92f25d4dfa0bcc7c365c3b9db0f980e670b95`: checked exact paths `proofs/Erdos687.erdos_687.variants.maier_pomerance.lean`, `proofs/Erdos687.erdos_687.variants.maier_pomerance.R1.H1.lean` against the supplied proofs-tree listing; none was present. This is a path-presence check, not a source compilation or a pending-submission audit. Problem record returned 100 of 1157 declarations; pinned declaration records above are the evidence used where full Lean sources were not downloaded. Desk availability and pending submissions were not checked.
