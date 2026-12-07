# Erdős Problem 213

**Left to Solve ID** `Erdos213.erdos_213`

Let $n \geq 4$. Are there $n$ points in $\mathbb{R}^2$, no three on a line and no four on a circle,
such that all pairwise distances are integers?

[Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos213.erdos_213) · [indexed statement record](https://wiki.lefttosolve.com/api/problem/Erdos213.erdos_213) · [Lean statement record](https://wiki.lefttosolve.com/api/problem/Erdos213.erdos_213)

Original statement location: `FormalConjectures/ErdosProblems/213.lean:47`, as recorded by the wiki; original-source index revision `9097e2f90e66d2f6244209cb1c07f7120d17ec53`.

## Reduction and accepted work

Selected frontier route: [`Erdos213.erdos_213.R1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos213.erdos_213.R1.lean) → [`Erdos213.erdos_213.R1.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos213.erdos_213.R1.H2.R1.lean). Each reduction closes its parent only after its hypotheses are proved; the remaining selected leaf is below.

- [OMA.R_Erdos213_erdos_213_R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos213.erdos_213.R1.lean#L9-L9) (solved): `Prop := Erdos213.Erdos213For 7`

- [OMA.R_Erdos213_erdos_213_R1.main](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos213.erdos_213.R1.lean#L13-L18) (proved): `H1 → H2 → type_of% @Erdos213.erdos_213`

- [OMA.R_Erdos213_erdos_213_R1_H2_R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos213.erdos_213.R1.H2.R1.lean#L27-L27) (solved): The hereditary small cases: general-position integral point sets with 4, 5, or 6 points.

- [OMA.R_Erdos213_erdos_213_R1_H2_R1.main](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos213.erdos_213.R1.H2.R1.lean#L32-L36) (proved): `H1 → H2 → OMA.R_Erdos213_erdos_213_R1.H2`

- Accepted proof [`Erdos213.erdos_213.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Erdos213.erdos_213.R1.H1.lean): `OMA.R_Erdos213_erdos_213_R1.H1`.

- Accepted proof [`Erdos213.erdos_213.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Erdos213.erdos_213.R1.H2.R1.H1.lean): `OMA.R_Erdos213_erdos_213_R1_H2_R1.H1`.

## Remaining Lean goal

For every n≥8, construct n planar points with integer pairwise distances, no three collinear and no four cocircular. The exact predicate is Erdos213.Erdos213For.

Open leaf **`Erdos213.erdos_213.R1.H2.R1.H2`**: [OMA.R_Erdos213_erdos_213_R1_H2_R1.H2](https://wiki.lefttosolve.com/api/decl/896848) in [pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos213.erdos_213.R1.H2.R1.lean).

```lean
Prop := ∀ n : ℕ, 8 ≤ n → Erdos213.Erdos213For n
```

The open core: general-position integral point sets with 8 or more points.

The selected frontier reports no ready reuse proof. No adapted `OMA.solution` is proposed here, and `oma.sh check` was not run. Shared short names must be resolved in the linked declaration namespace before copying any helper.

## Proof lead

Seek an integer-distance configuration construction preserving both the no-three-collinear and no-four-cocircular conditions when extending a witness from n to n+1 for n≥8. Prove that extension lemma and certify its base case. The frontier does not expose the predicate body, so inspection of the pinned statement is required before treating this induction route as feasible. This lead is unverified; no new computation or Lean proof was performed for this dossier.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80` (built 2026-12-07T18:41:45.201Z). The batch frontier supplies the selected route; the problem API supplies the statement, file inventory, and indexed declarations. Only the first 64 of 64 declarations were returned; linked declaration records identify leaves absent from that page.

Upstream main snapshot `ebe92f25d4dfa0bcc7c365c3b9db0f980e670b95`: checked exact root path `proofs/Erdos213.erdos_213.lean` and `proofs/Erdos213.erdos_213.R1.H2.R1.H2.lean`. None is present in the supplied complete proofs-tree inventory. This is a path-presence check, not compilation or a pending-submission audit. Wiki and repository dossier checks found no existing dossier for this target. Desk availability and pending submissions were not checked; no claim or submission was made.
