# Erdős Problem 1002

**Left to Solve ID** `Erdos1002.erdos_1002`

For any $0<\alpha<1$, let $f(\alpha,n)=\frac{1}{\log n}\sum_{1\leq k\leq n}(\tfrac{1}{2}-
\{ \alpha k\})$. Does $f(\alpha,n)$ have an asymptotic distribution function?

[Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos1002.erdos_1002) · [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/1002.lean#L42).

## Reduction and accepted work

- [Erdos1002.erdos_1002.R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos1002.erdos_1002.R1.lean) — Erdős 1002: separate the Fourier input from probabilistic transport. Its checked implication is `H1 → H2 → H3 → H4 → type_of% @Erdos1002.erdos_1002`; it composes hypotheses and is not a proof of the open input.
- Accepted sibling [Erdos1002.erdos_1002.R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Erdos1002.erdos_1002.R1.H2.lean): Lévy transport: the preceding characteristic-function convergence implies convergence
of the finite distribution functions to the Cauchy distribution function at every real
threshold.
- Accepted sibling [Erdos1002.erdos_1002.R1.H3](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Erdos1002.erdos_1002.R1.H3.lean): The centered Cauchy law of scale `1/(2π)` has a monotone distribution function with
the correct endpoint limits.
- Accepted sibling [Erdos1002.erdos_1002.R1.H4](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Erdos1002.erdos_1002.R1.H4.lean): Measure accounting: the volume of rotation sums below a threshold in the unit interval
is the value of the corresponding pushforward law on `Iic`.

## Remaining Lean goal

[Exact Lean declaration](https://wiki.lefttosolve.com/api/decl/812608)

**`Erdos1002.erdos_1002.R1.H1`** — [pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos1002.erdos_1002.R1.lean#L23-L30) (`OMA.R_Erdos1002_erdos_1002_R1.H1`).

Fourier input: the characteristic functions of the finite normalized rotation-sum
laws converge pointwise to those of the centered Cauchy law of scale `1/(2π)`.

```lean
let f : ℝ → ℕ → ℝ := fun α n ↦ (1 / Real.log n) * ∑ k ∈ Icc (1 : ℕ) n, (1 / 2 - Int.fract (α * k)) let γ : ℝ≥0 := ⟨(2 * Real.pi)⁻¹, by positivity⟩ ∀ t : ℝ, Tendsto (fun n : ℕ ↦ charFun ((volume.restrict (Ioo (0 : ℝ) 1)).map (fun α ↦ f α n)) t) atTop (𝓝 (charFun (ProbabilityTheory.cauchyMeasure 0 γ) t))
```

The supplied frontier reports no ready reuse proof for this leaf. No adapted `OMA.solution` was proposed or downloaded, and `oma.sh check` was not run.

## Proof lead

Prove convergence of the characteristic functions of the normalized fractional-part sums to the displayed Cauchy characteristic function. Start with an exact Fourier expansion and control the logarithmic normalization and restricted-volume probability measure; a central-limit argument for independent summands does not apply directly. This is a proposed route, not a verified proof or a checked published-result match.

## Verification

Checked 2026-12-07. Wiki index `5f302851fdad06232e043f894cce5cc07b09bb80` (built 2026-12-07T18:41:45.201Z); formal-conjectures source revision `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. The wiki dossier endpoint returned no dossier; no local dossier existed when this file was created. Used the shared throttled `get.py` for dossier and problem records.

Upstream main snapshot `ebe92f25d4dfa0bcc7c365c3b9db0f980e670b95`: checked exact paths `proofs/Erdos1002.erdos_1002.lean`, `proofs/Erdos1002.erdos_1002.R1.H1.lean` against the supplied proofs-tree listing; none was present. This is a path-presence check, not a source compilation or a pending-submission audit. Problem record returned 8 of 8 declarations; pinned declaration records above are the evidence used where full Lean sources were not downloaded. Desk availability and pending submissions were not checked.
