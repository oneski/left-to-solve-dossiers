# arxiv-1903.09619

**Left to Solve ID** `arxiv-1903.09619`

This problem asks for arxiv-1903.09619. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/statements/arxiv-1903.09619.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-1903.09619)

## Reduction and accepted work

The selected conditional route is listed below; each reduction derives its parent only after its hypotheses are supplied. [R1](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/reductions/arxiv-1903.09619.R1.lean)

The selected route lists its open inputs below.

## Remaining Lean goal

- `arxiv-1903.09619.R1.H1` · [Lean declaration 955247](https://wiki.lefttosolve.com/api/decl/955247).

```lean
Tendsto (fun n : ℕ => (Nat.primeCounting n : ℝ)*Real.log n/n) atTop (𝓝 1) ∧ Tendsto (fun n : ℕ => (Nat.nth Nat.Prime (n-1) : ℝ)/((n:ℝ)*Real.log n)) atTop (𝓝 1)
```
- `arxiv-1903.09619.R1.H2` · [Lean declaration 955248](https://wiki.lefttosolve.com/api/decl/955248).

```lean
∃ b : ℝ, 0<b ∧ b<1 ∧ Tendsto (fun n : ℕ => G b n/(Nat.primeCounting n:ℝ)) atTop (𝓝 1)
```

`arxiv-1903.09619.R1.H1`: The classical prime number theorem, in counting and nth-prime forms.

`arxiv-1903.09619.R1.H2`: Only the counting-function assertion of Bal and Bhatnagar.

## Proof lead

Formalize the prime-counting and nth-prime asymptotic equivalence with one-indexed nth primes and n-1. For the G b n limit, identify a uniform b in (0,1) and bound its exceptional primes relative to pi(n); the prime number theorem alone does not establish the second limit. This is an unverified research lead. No computation or Lean check was run for this dossier. No reusable proof is recommended without downloading and comparing its definitions and `OMA.solution`; no `oma.sh check` was run. Desk availability and pending submissions were not checked.

## Verification

Checked 2026-12-07 against wiki index `b5e5328b95fd573da1ae6e0464c7d6c0395b071f`. The wiki reported no existing dossier. Upstream revision `1e99b5a3aec37484f26b0f846707cc3bc7f14151` has no file at `proofs/arxiv-1903.09619.lean`, `proofs/arxiv-1903.09619.R1.H1.lean`, `proofs/arxiv-1903.09619.R1.H2.lean`. The checks cover the indexed declarations and exact proof paths. [Frontier](https://wiki.lefttosolve.com/api/frontier/arxiv-1903.09619)
