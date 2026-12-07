# Littlewood conjectures

**Left to Solve ID** `LittlewoodConjecture.littlewood_conjecture`

For any two real numbers $\alpha$ and $\beta$, $$   \liminf_{n\to\infty} n\||n\alpha\||\||n\beta\|| = 0 $$ where $\||x\|| := \min(|x - \lfloor x \rfloor|, |x - \lceil x \rceil|)$ is the distance to the nearest integer.

[Wiki problem](https://wiki.lefttosolve.com/api/problem/LittlewoodConjecture.littlewood_conjecture) · [Pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/statements/LittlewoodConjecture.littlewood_conjecture.lean)

## Reduction and accepted work

The selected frontier route is [`LittlewoodConjecture.littlewood_conjecture.R1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/LittlewoodConjecture.littlewood_conjecture.R1.lean) → [`LittlewoodConjecture.littlewood_conjecture.R1.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/LittlewoodConjecture.littlewood_conjecture.R1.H2.R1.lean) → [`LittlewoodConjecture.littlewood_conjecture.R1.H2.R1.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/LittlewoodConjecture.littlewood_conjecture.R1.H2.R1.H2.R1.lean). Each reduction derives its parent from its hypotheses; these are conditional implications, not proofs of the open leaf.

- Accepted indexed proof [`LittlewoodConjecture.littlewood_conjecture.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/LittlewoodConjecture.littlewood_conjecture.R1.H1.lean) closes that named sibling obligation; its indexed conclusion is `The case of a rational α.`. It does not close the remaining leaf below.
- Accepted indexed proof [`LittlewoodConjecture.littlewood_conjecture.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/LittlewoodConjecture.littlewood_conjecture.R1.H2.R1.H1.lean) closes that named sibling obligation; its indexed conclusion is `If α is not badly approximable the conjecture holds for (α, β).`. It does not close the remaining leaf below.
- Accepted indexed proof [`LittlewoodConjecture.littlewood_conjecture.R1.H2.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/LittlewoodConjecture.littlewood_conjecture.R1.H2.R1.H2.R1.H1.lean) closes that named sibling obligation. It does not close the remaining leaf below.

## Remaining Lean goal

For two irrational numbers each having an eventual one-dimensional bad-approximation lower bound, find arbitrarily late common denominators making the product of both nearest-integer errors arbitrarily small.

Open leaf: [`LittlewoodConjecture.littlewood_conjecture.R1.H2.R1.H2.R1.H2`](https://wiki.lefttosolve.com/api/decl/932515) in [pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/LittlewoodConjecture.littlewood_conjecture.R1.H2.R1.H2.R1.lean).

```lean
∀ α β : ℝ, Irrational α → Irrational β → (∃ m₁ N₁ : ℕ, 1 ≤ m₁ ∧ ∀ n : ℕ, N₁ ≤ n → 1 ≤ (m₁ : ℝ) * ((n : ℝ) * distToNearestInt (n * α))) → (∃ m₂ N₂ : ℕ, 1 ≤ m₂ ∧ ∀ n : ℕ, N₂ ≤ n → 1 ≤ (m₂ : ℝ) * ((n : ℝ) * distToNearestInt (n * β))) → ∀ k N : ℕ, 1 ≤ k → ∃ n : ℕ, N ≤ n ∧ (k : ℝ) * ((n : ℝ) * distToNearestInt (n * α) * distToNearestInt (n * β)) < 1
```

The displayed quantifiers and side conditions are part of the obligation. Definitions and namespace context must be taken from the linked declaration/source. The frontier marks no ready reuse proof for this leaf; no downloaded `OMA.solution` is proposed and `oma.sh check` was not run.

## Proof lead

Prove simultaneous approximation for two badly approximable irrationals with arbitrary tail N and accuracy 1/k. Separate one-dimensional Dirichlet approximations do not guarantee a common denominator. This is a proposed, unverified route; no computation or Lean proof was performed for this dossier.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80` (built `2026-12-07T18:41:45.201Z`). The wiki problem and dossier endpoints were fetched; no existing wiki dossier was returned. The supplied upstream `main` proof-tree snapshot at `ebe92f25d4dfa0bcc7c365c3b9db0f980e670b95` was checked for exact paths `proofs/LittlewoodConjecture.littlewood_conjecture.lean` and `proofs/LittlewoodConjecture.littlewood_conjecture.R1.H2.R1.H2.R1.H2.lean`: all absent. This is a path-presence check, not a source compilation or an exhaustive search of alternate proof routes. The root catalog statement and pinned leaf declaration above are the statement evidence; full reduction sources were not downloaded. Pending submissions and desk availability were not checked.
