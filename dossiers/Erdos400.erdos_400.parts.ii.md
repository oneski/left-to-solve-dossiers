# Erdős Problem 400 — ii

**Left to Solve ID** `Erdos400.erdos_400.parts.ii`

The target asks for a normal-order asymptotic, in density one, for the arithmetic function g k n. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/400.lean#L55) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos400.erdos_400.parts.ii)

## Reduction and accepted work

`Erdos400.erdos_400.parts.ii.R1` has conditional conclusion `H1 → H2 → type_of% @Erdos400.erdos_400.parts.ii`. The accepted sibling `Erdos400.erdos_400.parts.ii.R1.H1` proves `OMA.R_Erdos400_erdos_400_parts_ii_R1.H1`. Its role: Window-truncation and log-replacement bridge: normal order `c * Real.log n` for `Erdos400.g k n`
implies the endpoint concentration `|g_k(n) - c * Real.log x| ≤ ε * Real.log x` for almost all
`n ∈ Icc 1 x`. [R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos400.erdos_400.parts.ii.R1.lean)

Accepted proof files on this route include [R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Erdos400.erdos_400.parts.ii.R1.H1.lean).

## Remaining Lean goal

- `Erdos400.erdos_400.parts.ii.R1.H2` · [Lean declaration 907671](https://wiki.lefttosolve.com/api/decl/907671).

```lean
∀ k : ℕ, 2 ≤ k → ∃ c : ℝ, ∀ ε : ℝ, 0 < ε → Tendsto (fun x : ℕ => (((Icc 1 x).filter (fun n => |(Erdos400.g k n : ℝ) - c * Real.log (n : ℝ)| ≤ ε * Real.log (n : ℝ))).card : ℝ) / (x : ℝ)) atTop (𝓝 1)
```

## Proof lead

Unfold g k n and express it as additive contributions over prime-power divisors. Prove a normal-order theorem with an explicit candidate c and turn exceptional-set estimates into density one; an average-value asymptotic alone does not imply concentration. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/Erdos400.erdos_400.parts.ii.lean`, `proofs/Erdos400.erdos_400.parts.ii.R1.H2.lean`. The checks cover the indexed declarations and exact proof paths. [Frontier](https://wiki.lefttosolve.com/api/frontier/Erdos400.erdos_400.parts.ii) Full Lean sources were not downloaded or compiled in this pass; the pinned declaration records and indexed solution signatures are the evidence used. No reuse proof was proposed or checked with `oma.sh check`. Pending submissions and desk availability were not checked.
