# Simple zeros of the Riemann zeta function on the critical line — distinct prop lt

**Left to Solve ID** `DirichletCharacter.distinct_prop_lt`

The target gives a lower proportion of distinct zeros for primitive Dirichlet L-functions. [Wiki problem](https://wiki.lefttosolve.com/api/problem/DirichletCharacter.distinct_prop_lt); [Lean statement record](https://wiki.lefttosolve.com/api/problem/DirichletCharacter.distinct_prop_lt).

## Reduction and accepted work

Selected frontier route: [`DirichletCharacter.distinct_prop_lt.R2`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/DirichletCharacter.distinct_prop_lt.R2.lean). Each reduction derives its parent from its hypotheses; it is not an unconditional proof.

At `DirichletCharacter.distinct_prop_lt.R2`, the indexed composition theorem has type `H1 → H2 → type_of% @DirichletCharacter.distinct_prop_lt`.

- Accepted `DirichletCharacter.distinct_prop_lt.R2.H1`: Bridge: a rational proportion `a / b` attained up to `1 / j` for every `j` gives the target. [Declaration](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/DirichletCharacter.distinct_prop_lt.R2.lean#L22-L28); [proof](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/DirichletCharacter.distinct_prop_lt.R2.H1.lean).

## Remaining Lean goal

Open leaf **`DirichletCharacter.distinct_prop_lt.R2.H2`**, declaration `OMA.R_DirichletCharacter_distinct_prop_lt_R2.H2` ([pinned source](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/DirichletCharacter.distinct_prop_lt.R2.lean#L31-L35); [wiki declaration](https://wiki.lefttosolve.com/api/decl/811153)).

```lean
∀ (M : ℕ) [NeZero M] (χ : DirichletCharacter ℂ M), χ.IsPrimitive → ∃ a b : ℕ, 0 < b ∧ (3 - montgomeryTaylorConst⁻¹) / 2 < (a : ℝ) / b ∧ ∀ j : ℕ, 1 ≤ j → ∃ T₀ : ℝ, ∀ T ≥ T₀, j * a * N (DirichletCharacter.LFunction χ) T (2 * T) ≤ j * b * Nd (DirichletCharacter.LFunction χ) T (2 * T) + b * N (DirichletCharacter.LFunction χ) T (2 * T)
```

The frontier lists no ready reuse proof for this leaf. No adapted `OMA.solution` was proposed or downloaded, and `oma.sh check` was not run.

## Proof lead

First prove an eventual rational lower bound a/b for Nd/N strictly above the displayed Montgomery–Taylor threshold. Then clear denominators uniformly for each j, retaining the additive b*N slack. Check that the analytic input counts distinct zeros using exactly Nd and the same dyadic interval [T,2T]. This is a proposed, unverified route; no new Lean proof or computational range was checked.

## Verification

Checked 2026-12-07 using wiki index `5f302851fdad06232e043f894cce5cc07b09bb80` (built 2026-12-07T18:41:45.201Z). The wiki dossier endpoint reported no existing dossier; the local destination was absent before writing. Frontier data is the supplied batch snapshot. The supplied upstream `main` proof-tree snapshot is at `ebe92f25d4dfa0bcc7c365c3b9db0f980e670b95`. Exact paths checked: `proofs/DirichletCharacter.distinct_prop_lt.lean` and `proofs/DirichletCharacter.distinct_prop_lt.R2.H2.lean`: absent. This checks exact files, not all possible ancestor closures. Full Lean sources were not downloaded; pinned wiki declaration records and their signatures are the evidence used. Pending submissions and desk availability were not checked.
