# The Sato–Tate conjecture

**Left to Solve ID** `SatoTateConjecture.satoTate_conjecture`

**The Sato–Tate conjecture**: for a non-CM elliptic curve $E$ over $\mathbb{Q}$ and
$-1 \le a \le b \le 1$, the proportion of primes $p < N$ whose normalized coefficient
belongs to $[a,b]$ tends to
$$
\frac{2}{\pi}\int_a^b \sqrt{1-x^2}\,dx
$$
as $N \to \infty$.

The finitely many primes where the supplied equation fails to have integral
coefficients and nonsingular reduction do not affect this limit.

[Wiki problem](https://wiki.lefttosolve.com/api/problem/SatoTateConjecture.satoTate_conjecture) · [indexed statement record](https://wiki.lefttosolve.com/api/problem/SatoTateConjecture.satoTate_conjecture) · [Lean statement record](https://wiki.lefttosolve.com/api/problem/SatoTateConjecture.satoTate_conjecture)

Original statement location: `FormalConjectures/Wikipedia/SatoTateConjecture.lean:169`, as recorded by the wiki; original-source index revision `9097e2f90e66d2f6244209cb1c07f7120d17ec53`.

## Reduction and accepted work

Selected frontier route: [`SatoTateConjecture.satoTate_conjecture.R1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/SatoTateConjecture.satoTate_conjecture.R1.lean) → [`SatoTateConjecture.satoTate_conjecture.R1.H1.R1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/SatoTateConjecture.satoTate_conjecture.R1.H1.R1.lean). Each reduction closes its parent only after its hypotheses are proved; the remaining selected leaf is below.

- [OMA.R_SatoTateConjecture_satoTate_conjecture_R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/SatoTateConjecture.satoTate_conjecture.R1.lean#L20-L22) (solved): Pushforward of the angular Sato–Tate density by cosine.

- [OMA.R_SatoTateConjecture_satoTate_conjecture_R1.main](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/SatoTateConjecture.satoTate_conjecture.R1.lean#L24-L43) (proved): `H1 → H2 → type_of% @SatoTateConjecture.satoTate_conjecture`

- [OMA.R_SatoTateConjecture_satoTate_conjecture_R1_H1_R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/SatoTateConjecture.satoTate_conjecture.R1.H1.R1.lean#L13-L15) (solved): Hasse's bound outside the finitely many exceptional primes of the model.

- [OMA.R_SatoTateConjecture_satoTate_conjecture_R1_H1_R1.main](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/SatoTateConjecture.satoTate_conjecture.R1.H1.R1.lean#L229-L273) (proved): `H1 → H2 → OMA.R_SatoTateConjecture_satoTate_conjecture_R1.H1`

- Accepted proof [`SatoTateConjecture.satoTate_conjecture.R1.H1.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/SatoTateConjecture.satoTate_conjecture.R1.H1.R1.H1.lean): closes this named sibling hypothesis on the route; full proof source is linked (its solution declaration is not in the first declaration page).

- Accepted proof [`SatoTateConjecture.satoTate_conjecture.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/SatoTateConjecture.satoTate_conjecture.R1.H2.lean): `OMA.R_SatoTateConjecture_satoTate_conjecture_R1.H2`.

## Remaining Lean goal

Every positive Chebyshev-U moment of normalized prime traces of a non-CM elliptic curve over ℚ tends to zero.

Open leaf **`SatoTateConjecture.satoTate_conjecture.R1.H1.R1.H2`**: [OMA.R_SatoTateConjecture_satoTate_conjecture_R1_H1_R1.H2](https://wiki.lefttosolve.com/api/decl/947371) in [pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/SatoTateConjecture.satoTate_conjecture.R1.H1.R1.lean).

```lean
Prop := ∀ (E : WeierstrassCurve ℚ) [E.IsElliptic], ¬ HasCM E → ∀ m : ℕ, 1 ≤ m → Tendsto (fun N : ℕ => (∑ p ∈ Nat.primesBelow N, (U ℝ (m : ℤ)).eval (normalisedAp E p)) / ((Nat.primesBelow N).card : ℝ)) atTop (𝓝 0)
```

Vanishing of every nonconstant symmetric-power character average.

The selected frontier reports no ready reuse proof. No adapted `OMA.solution` is proposed here, and `oma.sh check` was not run. Shared short names must be resolved in the linked declaration namespace before copying any helper.

## Proof lead

Prove vanishing of every positive Chebyshev-U moment of normalized Frobenius traces for a non-CM elliptic curve over ℚ. Establish the bridge to symmetric-power L-functions, including bad-prime terms and normalization of normalisedAp. This is the deep equidistribution input; polynomial approximation alone only handles the subsequent reduction. This lead is unverified; no new computation or Lean proof was performed for this dossier.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80` (built 2026-12-07T18:41:45.201Z). The batch frontier supplies the selected route; the problem API supplies the statement, file inventory, and indexed declarations. Only the first 96 of 96 declarations were returned; linked declaration records identify leaves absent from that page.

Upstream main snapshot `ebe92f25d4dfa0bcc7c365c3b9db0f980e670b95`: checked exact root path `proofs/SatoTateConjecture.satoTate_conjecture.lean` and `proofs/SatoTateConjecture.satoTate_conjecture.R1.H1.R1.H2.lean`. None is present in the supplied complete proofs-tree inventory. This is a path-presence check, not compilation or a pending-submission audit. Wiki and repository dossier checks found no existing dossier for this target. Desk availability and pending submissions were not checked; no claim or submission was made.
