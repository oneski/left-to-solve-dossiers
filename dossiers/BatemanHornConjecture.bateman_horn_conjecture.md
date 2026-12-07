# The Bateman-Horn Conjecture

**Left to Solve ID** `BatemanHornConjecture.bateman_horn_conjecture`

**The Bateman-Horn Conjecture**
Given a finite collection of distinct irreducible polynomials non-constant $f_1, f_2, \dots, f_k \in \mathbb{Z}[x]$
with positive leading coefficients that satisfy the Schinzel condition, the number
of positive integers $n \leq x$ for which all polynomials $f_i$ are simultaneously prime is
asymptotic to:
$$\frac{C}{D} \frac{x}{(\log x)^k}$$
where $D = \prod_i \deg(f_i)$ and $C$ is the Bateman-Horn constant given by the convergent
infinite product:
$$C = \prod_{p\in\mathbb{P}} (1 - 1/p)^{-k} (1 - \omega_p/p)$$
Here $\omega_p$ is the number of residue classes modulo $p$ for which at least one polynomial
vanishes. The product is only conditionally convergent: it is the limit as $N \to \infty$ of the
partial products over the primes $p < N$.

[Wiki problem](https://wiki.lefttosolve.com/api/problem/BatemanHornConjecture.bateman_horn_conjecture) · [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/BatemanHornConjecture.lean#L82).

## Reduction and accepted work

- [BatemanHornConjecture.bateman_horn_conjecture.R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/BatemanHornConjecture.bateman_horn_conjecture.R1.lean) — Bateman-Horn: everything that is known, proved from two classical theorems, and the open rest. Its checked implication is `H1 → H2 → H3 → type_of% @BatemanHornConjecture.bateman_horn_conjecture`; it composes hypotheses and is not a proof of the open input.
- [BatemanHornConjecture.bateman_horn_conjecture.R1.H3.R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/BatemanHornConjecture.bateman_horn_conjecture.R1.H3.R1.lean) — Bateman–Horn Conjecture: Integer-Index Discretization and Polynomial Normalization. Its checked implication is `H1 → H2 → OMA.R_BatemanHornConjecture_bateman_horn_conjecture_R1.H3`; it composes hypotheses and is not a proof of the open input.
- Accepted sibling [BatemanHornConjecture.bateman_horn_conjecture.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/BatemanHornConjecture.bateman_horn_conjecture.R1.H1.lean): The prime number theorem in arithmetic progressions.
- Accepted sibling [BatemanHornConjecture.bateman_horn_conjecture.R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/BatemanHornConjecture.bateman_horn_conjecture.R1.H2.lean): Mertens' theorem for the number field of one irreducible polynomial of degree at least two,
in root-counting form: the series of `(ω_f(p) - 1) / p` over the primes converges.
- Accepted sibling [BatemanHornConjecture.bateman_horn_conjecture.R1.H3.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/BatemanHornConjecture.bateman_horn_conjecture.R1.H3.R1.H1.lean): Bridge: discrete-to-continuous asymptotic transfer via `⌊x⌋₊ ~ x` and `log ⌊x⌋₊ ~ log x`,
together with positivity of `DegreesProduct` and nonzero constant term in the single-polynomial
degree `≥ 2` regime.

## Remaining Lean goal

[Exact Lean declaration](https://wiki.lefttosolve.com/api/decl/804340)

**`BatemanHornConjecture.bateman_horn_conjecture.R1.H3.R1.H2`** — [pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/BatemanHornConjecture.bateman_horn_conjecture.R1.H3.R1.lean#L46-L53) (`OMA.R_BatemanHornConjecture_bateman_horn_conjecture_R1_H3_R1.H2`).

Discrete `N : ℕ` Bateman–Horn asymptotic for normalized admissible families with
`0 < DegreesProduct polys` and either `2 ≤ polys.card` or a single polynomial of degree `≥ 2`
with nonzero constant term.

```lean
∀ polys : Finset ℤ[X], polys.Nonempty → (∀ f ∈ polys, BunyakovskyCondition f) → SchinzelCondition polys → 0 < DegreesProduct polys → (2 ≤ polys.card ∨ ∃ f : ℤ[X], polys = {f} ∧ 2 ≤ f.natDegree ∧ f.coeff 0 ≠ 0) → ∀ C : ℝ, 0 < C → Tendsto (BatemanHornPartialProduct polys) atTop (𝓝 C) → (fun N : ℕ => (((Finset.range (N + 1)).filter (fun n : ℕ => ∀ f ∈ polys, (f.eval (n : ℤ)).natAbs.Prime)).card : ℝ)) ~[atTop] (fun N : ℕ => C / (DegreesProduct polys : ℝ) * (N : ℝ) / (Real.log (N : ℝ)) ^ polys.card)
```

The supplied frontier reports no ready reuse proof for this leaf. No adapted `OMA.solution` was proposed or downloaded, and `oma.sh check` was not run.

## Proof lead

Treat the prime-value asymptotic for the nonlinear or multiple-polynomial cases as the main conjectural input. First bridge the exact signed integer evaluation/natAbs convention to a counting formulation; convergence of the local Euler product alone does not establish prime-value asymptotics. This is a proposed route, not a verified proof or a checked published-result match.

## Verification

Checked 2026-12-07. Wiki index `5f302851fdad06232e043f894cce5cc07b09bb80` (built 2026-12-07T18:41:45.201Z); formal-conjectures source revision `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. The wiki dossier endpoint returned no dossier; no local dossier existed when this file was created. Used the shared throttled `get.py` for dossier and problem records.

Upstream main snapshot `ebe92f25d4dfa0bcc7c365c3b9db0f980e670b95`: checked exact paths `proofs/BatemanHornConjecture.bateman_horn_conjecture.lean`, `proofs/BatemanHornConjecture.bateman_horn_conjecture.R1.H3.R1.H2.lean` against the supplied proofs-tree listing; none was present. This is a path-presence check, not a source compilation or a pending-submission audit. Problem record returned 100 of 140 declarations; pinned declaration records above are the evidence used where full Lean sources were not downloaded. Desk availability and pending submissions were not checked.
