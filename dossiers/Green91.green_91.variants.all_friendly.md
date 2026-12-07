# Ben Green's Open Problem 91 — all friendly

**Left to Solve ID** `Green91.green_91.variants.all_friendly`

Is there almost surely a bipartition of $G(n, \frac{1}{2})$ into two sets of $n/2$ vertices with
the property that all vertices have more neighbours on their own side than on the other?

[Gr24] reports that the authors of [FKNSS22] believe this may be true. Minzer, Sah and Sawhney
[MSS24, Theorem 1.3] prove it, conditional on a numerical hypothesis [MSS24, Assumption 1.5] that
they check by computer, partly with interval arithmetic and partly in floating point only. Under
the same hypothesis they find the critical margin: for every $\varepsilon > 0$, with high
probability there is a bisection in which every vertex has at least
$(\gamma - \varepsilon)\sqrt{n}$ more neighbours in its own part than in the other, but none with
$(\gamma + \varepsilon)\sqrt{n}$. Here $\gamma = \gamma_{\mathrm{crit}} / \sqrt{2} \approx 0.17566$,
and $\gamma_{\mathrm{crit}}$ is defined by an optimisation problem for Gaussian tail
probabilities [MSS24, Definition 1.2].

[Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/GreensOpenProblems/91.lean#L116) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Green91.green_91.variants.all_friendly) · [Problem record](https://wiki.lefttosolve.com/api/problem/Green91.green_91.variants.all_friendly)

## Reduction and accepted work

Selected frontier route: `Green91.green_91.variants.all_friendly.R1` → `Green91.green_91.variants.all_friendly.R1.H1.R2` → `Green91.green_91.variants.all_friendly.R1.H1.R2.H1.R1`. Reduction theorems derive their target conditionally; they do not prove the remaining leaf.

- [Pinned `Green91.green_91.variants.all_friendly.R1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Green91.green_91.variants.all_friendly.R1.lean)
- [Pinned `Green91.green_91.variants.all_friendly.R1.H1.R2`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Green91.green_91.variants.all_friendly.R1.H1.R2.lean)
- [Pinned `Green91.green_91.variants.all_friendly.R1.H1.R2.H1.R1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Green91.green_91.variants.all_friendly.R1.H1.R2.H1.R1.lean)

Supporting solved hypothesis [`OMA.R_Green91_green_91_variants_all_friendly_R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Green91.green_91.variants.all_friendly.R1.lean#L116-L118): Deleting a fixed vertex preserves the binomial random graph law on
the remaining labeled vertices.

Supporting solved hypothesis [`OMA.R_Green91_green_91_variants_all_friendly_R1_H1_R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Green91.green_91.variants.all_friendly.R1.H1.R2.lean#L43-L53): Theorem 2.2, specialized to the permutation-invariant event of having an equipartition with a prescribed margin. The radius here is any fixed positive multiple of sqrt(m), which eventually dominates the radius in Theorem 2.2 at any fixed error tolerance.

Supporting solved hypothesis [`OMA.R_Green91_green_91_variants_all_friendly_R1_H1_R2_H1_R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Green91.green_91.variants.all_friendly.R1.H1.R2.H1.R1.lean#L13-L26): Finite second moment. Use one fixed cut and one representative for each overlap.

Accepted proof files on this route (their node names identify the discharged hypotheses):

- [`proofs/Green91.green_91.variants.all_friendly.R1.H1.R2.H1.R1.H1.lean`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Green91.green_91.variants.all_friendly.R1.H1.R2.H1.R1.H1.lean)
- [`proofs/Green91.green_91.variants.all_friendly.R1.H1.R2.H2.lean`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Green91.green_91.variants.all_friendly.R1.H1.R2.H2.lean)
- [`proofs/Green91.green_91.variants.all_friendly.R1.H2.lean`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Green91.green_91.variants.all_friendly.R1.H2.lean)

## Remaining Lean goal

Open leaf **`Green91.green_91.variants.all_friendly.R1.H1.R2.H1.R1.H2`**: [pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Green91.green_91.variants.all_friendly.R1.H1.R2.H1.R1.lean#L30-L41) · [declaration record](https://wiki.lefttosolve.com/api/decl/929812).

```lean
Prop := ∃ c : ℝ, 0 < c ∧ ∃ C : ℝ, 0 < C ∧ ∀ᶠ m : ℕ in atTop, ∀ (s : Finset (Fin (2*m))) (t : ℕ → Finset (Fin (2*m))), s.card = m → (∀ k ≤ m, (t k).card = m ∧ (t k ∩ s).card = k) → let h := c * Real.sqrt m let good := fun (G : SimpleGraph (Fin (2*m))) (u : Finset (Fin (2*m))) => ∀ v, h ≤ (friendliness G u v : ℝ) let F : ℝ := ((univ.filter fun G : SimpleGraph (Fin (2*m)) => good G s).card : ℕ) let J := fun k : ℕ => (((univ.filter fun G : SimpleGraph (Fin (2*m)) => good G (t k) ∧ good G s).card : ℕ) : ℝ) (2 : ℝ)^((2*m).choose 2) * (∑ k ∈ range (m+1), (m.choose k : ℝ)^2 * J k) < C * ((2*m).choose m : ℝ) * F^2
```

The frontier marks no ready reuse proof for this leaf. No candidate `OMA.solution` was downloaded or checked with `oma.sh check`.

## Proof lead

Prove the displayed overlap-weighted second-moment bound for friendly balanced cuts. Separate overlap k near 0 or m from the central range and control the joint probability J k uniformly; the constant c must be chosen before m. This lead is proposed and unverified; no published theorem is asserted to match the exact goal.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80` (built `2026-12-07T18:41:45.201Z`). The wiki dossier endpoint reported no dossier and the local destination was absent. The supplied upstream `main` snapshot is `ebe92f25d4dfa0bcc7c365c3b9db0f980e670b95`; its proofs tree was checked for exact paths `proofs/Green91.green_91.variants.all_friendly.lean`, `proofs/Green91.green_91.variants.all_friendly.R1.H1.R2.H1.R1.H2.lean`, all absent. Leaf wording and solved statuses come from the problem declaration record; full Lean sources were not downloaded. Batch-20 supplies the selected frontier, so this is snapshot evidence rather than a fresh desk or pending-submission check. No claims, submissions, or Lean compilation were performed.
