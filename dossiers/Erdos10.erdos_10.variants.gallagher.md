# Erdős Problem 10 — gallagher

**Left to Solve ID** `Erdos10.erdos_10.variants.gallagher`

Gallagher [Ga75] has shown that for any $ϵ > 0$ there exists $k(ϵ)$ such that the set of integers which are the sum of a prime and at most $k(ϵ)$ many powers of $2$ has lower density at least $1 - ϵ$. Ref: Gallagher, P. X., _Primes and powers of 2_.

[Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos10.erdos_10.variants.gallagher) · [Pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/statements/Erdos10.erdos_10.variants.gallagher.lean)

## Reduction and accepted work

The selected frontier route is [`Erdos10.erdos_10.variants.gallagher.R1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos10.erdos_10.variants.gallagher.R1.lean) → [`Erdos10.erdos_10.variants.gallagher.R1.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos10.erdos_10.variants.gallagher.R1.H2.R1.lean) → [`Erdos10.erdos_10.variants.gallagher.R1.H2.R1.H1.R1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos10.erdos_10.variants.gallagher.R1.H2.R1.H1.R1.lean) → [`Erdos10.erdos_10.variants.gallagher.R1.H2.R1.H1.R1.H1.R1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos10.erdos_10.variants.gallagher.R1.H2.R1.H1.R1.H1.R1.lean). Each reduction derives its parent from its hypotheses; these are conditional implications, not proofs of the open leaf.

- Accepted indexed proof [`Erdos10.erdos_10.variants.gallagher.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Erdos10.erdos_10.variants.gallagher.R1.H1.lean) closes that named sibling obligation; its indexed conclusion is `(fun x : ℝ ↦ x.sqrt * x.log) =o[atTop] _root_.id`. It does not close the remaining leaf below.
- Accepted indexed proof [`Erdos10.erdos_10.variants.gallagher.R1.H2.R1.H1.R1.H1.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Erdos10.erdos_10.variants.gallagher.R1.H2.R1.H1.R1.H1.R1.H1.lean) closes that named sibling obligation; its indexed conclusion is `{f : ℕ → ℝ} (hpos : 0 ≤ f) (hf : ∀ (σ' : ℝ), 1 < σ' → Summable (nterm f σ')) (hcheby : cheby f) (hG : ContinuousOn G {s | 1 ≤ s.re}) (hG' : Set.EqOn G (fun s ↦ LSeries f s - A / (s - 1)) {s | 1 < s.re}) : Tendsto (fun N => cumsum f N / N) atTop (𝓝 A)`. It does not close the remaining leaf below.
- Accepted indexed proof [`Erdos10.erdos_10.variants.gallagher.R1.H2.R1.H1.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Erdos10.erdos_10.variants.gallagher.R1.H2.R1.H1.R1.H2.lean) closes that named sibling obligation; its indexed conclusion is `(R : ℕ) [NeZero (PP R)] : ∑ x : ZMod (PP R), GG R x.val = (PP R : ℝ)`. It does not close the remaining leaf below.
- Accepted indexed proof [`Erdos10.erdos_10.variants.gallagher.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Erdos10.erdos_10.variants.gallagher.R1.H2.R1.H2.lean) closes that named sibling obligation. It does not close the remaining leaf below.

## Remaining Lean goal

For large k and eventually N, bound a prime-weighted Fourier energy against binary-block factors by an arbitrarily small multiple of the stated normalization, uniformly over the allowed B.

Open leaf: [`Erdos10.erdos_10.variants.gallagher.R1.H2.R1.H1.R1.H1.R1.H2`](https://wiki.lefttosolve.com/api/decl/812471) in [pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos10.erdos_10.variants.gallagher.R1.H2.R1.H1.R1.H1.R1.lean).

```lean
let v := fun j : ℕ => if (2*j+1).Prime then Real.log (2*j+1 : ℕ)/2 else 0 ∀ ε : ℝ, 0 < ε → ∃ k₀ : ℕ, ∀ k : ℕ, k₀ ≤ k → ∀ᶠ N : ℕ in Filter.atTop, ∀ B : ℕ, k*2^(k*B) ≤ N → N ≤ 4^(k*B) → (∑ m ∈ Finset.univ.erase (0 : ZMod (N + 3 * 2^(k*B) + 1)), ‖∑ x : ZMod (N + 3 * 2^(k*B) + 1), ((if x.val < N + 2^(k*B) then v x.val else 0 : ℝ) : ℂ) * ZMod.stdAddChar (-(m * x))‖ ^ 2 * ∏ j : Fin k, ‖∑ r ∈ Finset.range B, ZMod.stdAddChar (m * ((2 ^ ((j : ℕ) * B + r) : ℕ) : ZMod (N + 3 * 2^(k*B) + 1)))‖ ^ 2) ≤ ε * ((N + 3 * 2^(k*B) + 1 : ℕ) : ℝ) * (N : ℝ) * (((B ^ k : ℕ) : ℝ)) ^ 2
```

The displayed quantifiers and side conditions are part of the obligation. Definitions and namespace context must be taken from the linked declaration/source. The frontier marks no ready reuse proof for this leaf; no downloaded `OMA.solution` is proposed and `oma.sh check` was not run.

## Proof lead

Establish a minor-arc bound for the weighted odd-prime Fourier transform and the product of binary-block exponential sums, uniformly in B in the displayed N window. Parseval alone does not give the arbitrary ε saving. This is a proposed, unverified route; no computation or Lean proof was performed for this dossier.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80` (built `2026-12-07T18:41:45.201Z`). The wiki problem and dossier endpoints were fetched; no existing wiki dossier was returned. The supplied upstream `main` proof-tree snapshot at `ebe92f25d4dfa0bcc7c365c3b9db0f980e670b95` was checked for exact paths `proofs/Erdos10.erdos_10.variants.gallagher.lean` and `proofs/Erdos10.erdos_10.variants.gallagher.R1.H2.R1.H1.R1.H1.R1.H2.lean`: all absent. This is a path-presence check, not a source compilation or an exhaustive search of alternate proof routes. The root catalog statement and pinned leaf declaration above are the statement evidence; full reduction sources were not downloaded. Pending submissions and desk availability were not checked.
