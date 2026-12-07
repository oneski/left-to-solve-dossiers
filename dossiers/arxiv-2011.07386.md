# No walk to infinity on the primes of `ℤ[√2]`

**Left to Solve ID** `arxiv-2011.07386`

Source: https://arxiv.org/abs/2011.07386 Credit: @jarrettbranch In analogy with the Gaussian moat problem, the paper models walks on the primes of `ℤ[√2]`, which cluster near the asymptotes `y = ± x/√2`, and states: *we conjecture that there is no walk to infinity on `ℤ[√2]` primes with steps of bounded length.* Conventions: * `a + b√2 ∈ ℤ√2` (Mathlib's `Zsqrtd 2`) is drawn at the point `(a, b)` of the plane, and steps are measured in the Euclidean distance of these points. The primes are the prime elements of `ℤ√2`. * A walk to infinity with steps of length `≤ k` is an injective sequence of primes whose consecutive terms are at distance `≤ k` (injectivity forces it to leave every bounded region). * `main` states that for no `k` is there such a walk.

[Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2011.07386) · [Pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/statements/arxiv-2011.07386.lean)

## Reduction and accepted work

The selected frontier route is [`arxiv-2011.07386.R1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/arxiv-2011.07386.R1.lean). Each reduction derives its parent from its hypotheses; these are conditional implications, not proofs of the open leaf.

- Accepted indexed proof [`arxiv-2011.07386.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/arxiv-2011.07386.R1.H2.lean) closes that named sibling obligation; its indexed conclusion is `A prime in a split residue kernel has bounded absolute algebraic norm.`. It does not close the remaining leaf below.
- Accepted indexed proof [`arxiv-2011.07386.R1.H3`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/arxiv-2011.07386.R1.H3.lean) closes that named sibling obligation; its indexed conclusion is `For bounded algebraic norms there are only finitely many distinct close pairs.`. It does not close the remaining leaf below.

## Remaining Lean goal

For each step bound k, construct finitely many split-prime congruences and a finite L so every injective bounded-step path in ℤ[√2] meets one congruence by time L.

Open leaf: [`arxiv-2011.07386.R1.H1`](https://wiki.lefttosolve.com/api/decl/955734) in [pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/arxiv-2011.07386.R1.lean).

```lean
∀ k : ℕ, ∃ (P : Finset (ℕ × ℤ)) (L : ℕ), (∀ e ∈ P, e.1.Prime ∧ (e.1 : ℤ) ∣ e.2^2 - 2) ∧ ∀ s : ℕ → ℤ√2, Function.Injective s → (∀ n, dist2 (s (n+1)) (s n) ≤ (k:ℤ)^2) → ∃ n ≤ L, ∃ e ∈ P, (e.1 : ℤ) ∣ (s n).re + e.2*(s n).im
```

The displayed quantifiers and side conditions are part of the obligation. Definitions and namespace context must be taken from the linked declaration/source. The frontier marks no ready reuse proof for this leaf; no downloaded `OMA.solution` is proposed and `oma.sh check` was not run.

## Proof lead

Construct a finite collection of split prime ideals trapping every bounded-step injective path in ℤ[√2], and prove a uniform escape-time bound L. Divisibility by p of re+r*im must match the split-root certificate. This is a proposed, unverified route; no computation or Lean proof was performed for this dossier.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80` (built `2026-12-07T18:41:45.201Z`). The wiki problem and dossier endpoints were fetched; no existing wiki dossier was returned. The supplied upstream `main` proof-tree snapshot at `ebe92f25d4dfa0bcc7c365c3b9db0f980e670b95` was checked for exact paths `proofs/arxiv-2011.07386.lean` and `proofs/arxiv-2011.07386.R1.H1.lean`: all absent. This is a path-presence check, not a source compilation or an exhaustive search of alternate proof routes. The root catalog statement and pinned leaf declaration above are the statement evidence; full reduction sources were not downloaded. Pending submissions and desk availability were not checked.
