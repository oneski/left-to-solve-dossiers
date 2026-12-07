# Oppermann's Conjecture — ferreira large x

**Left to Solve ID** `Oppermann.oppermann_conjecture.ferreira_large_x`

Ferreira proved that Oppermann's conjecture is true for sufficiently large x.

[Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/Oppermann.lean#L117) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Oppermann.oppermann_conjecture.ferreira_large_x) · [Problem record](https://wiki.lefttosolve.com/api/problem/Oppermann.oppermann_conjecture.ferreira_large_x)

## Reduction and accepted work

Selected frontier route: `Oppermann.oppermann_conjecture.ferreira_large_x.R1`. Reduction theorems derive their target conditionally; they do not prove the remaining leaf.

- [Pinned `Oppermann.oppermann_conjecture.ferreira_large_x.R1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Oppermann.oppermann_conjecture.ferreira_large_x.R1.lean)

Supporting solved hypothesis [`OMA.R_Oppermann_oppermann_conjecture_ferreira_large_x_R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Oppermann.oppermann_conjecture.ferreira_large_x.R1.lean#L20-L25): Prime gaps below the square root from the N-th prime on imply both parts of Oppermann's
conjecture for every x with x (x - 1) above the N-th prime.

Accepted proof files on this route (their node names identify the discharged hypotheses):

- [`proofs/Oppermann.oppermann_conjecture.ferreira_large_x.R1.H2.lean`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Oppermann.oppermann_conjecture.ferreira_large_x.R1.H2.lean)

## Remaining Lean goal

Open leaf **`Oppermann.oppermann_conjecture.ferreira_large_x.R1.H1`**: [pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Oppermann.oppermann_conjecture.ferreira_large_x.R1.lean#L15-L16) · [declaration record](https://wiki.lefttosolve.com/api/decl/944203).

```lean
Prop := ∃ c > (0 : ℝ), ∀ᶠ n : ℕ in Filter.atTop, ((n + 1).nth Nat.Prime : ℝ) - (n.nth Nat.Prime : ℝ) < (n.nth Nat.Prime : ℝ) ^ (1 / (2 : ℝ) - c)
```

The frontier marks no ready reuse proof for this leaf. No candidate `OMA.solution` was downloaded or checked with `oma.sh check`.

## Proof lead

Prove the eventual prime-gap estimate with a fixed exponent strictly below 1/2. A bound of order √p or p^θ with θ>1/2 cannot feed this leaf; the exponent improvement itself is the unresolved step. This lead is proposed and unverified; no published theorem is asserted to match the exact goal.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80` (built `2026-12-07T18:41:45.201Z`). The wiki dossier endpoint reported no dossier and the local destination was absent. The supplied upstream `main` snapshot is `ebe92f25d4dfa0bcc7c365c3b9db0f980e670b95`; its proofs tree was checked for exact paths `proofs/Oppermann.oppermann_conjecture.ferreira_large_x.lean`, `proofs/Oppermann.oppermann_conjecture.ferreira_large_x.R1.H1.lean`, all absent. Leaf wording and solved statuses come from the problem declaration record; full Lean sources were not downloaded. Batch-20 supplies the selected frontier, so this is snapshot evidence rather than a fresh desk or pending-submission check. No claims, submissions, or Lean compilation were performed.
