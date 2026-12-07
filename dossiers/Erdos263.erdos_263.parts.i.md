# Erdős Problem 263 — i

**Left to Solve ID** `Erdos263.erdos_263.parts.i`

Study growth in a rational Egyptian-fraction iteration. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/263.lean#L67) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos263.erdos_263.parts.i)

## Reduction and accepted work

The selected conditional route is [R1](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/reductions/Erdos263.erdos_263.parts.i.R1.lean) → [R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/reductions/Erdos263.erdos_263.parts.i.R1.H2.R1.lean). Each reduction derives its parent from its hypotheses; the remaining inputs are listed below.

- [Erdos263.erdos_263.parts.i.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/proofs/Erdos263.erdos_263.parts.i.R1.H1.lean): Positivity, strict monotonicity, super-exponential tail bounds, and rational-exclusion bridge:
pure-`ℕ`/`ℚ` finite-prefix rational exclusion implies `Erdos263.erdos_263.parts.i`.

## Remaining Lean goal

**`Erdos263.erdos_263.parts.i.R1.H2.R1.H1`** — [declaration 898083](https://wiki.lefttosolve.com/api/decl/898083).

(2^(2^rational) : ℕ) orbit whose chosen denominators eventually exceed the inverse remainder plus one.

```lean
∀ r : ℚ, 0<r → ∀ s : ℕ, let D (t : ℚ) : ℕ := ⌊t⁻¹+3/2⌋₊ let F (t : ℚ) : ℚ := t-1/(D t:ℚ) let x (k : ℕ) := F^[k] r let a (k : ℕ) := D (x k) let g (k : ℕ) := (a k:ℝ)-1-(x k:ℝ)⁻¹ (∀ k, 0<x k) → Tendsto (fun k => (x k).num.natAbs) atTop atTop → Tendsto g atTop (𝓝 0) → Tendsto (fun k => ∑ i ∈ Finset.range k, g i) atTop atTop → (∀ C : ℕ, ∀ᶠ k in atTop, C*(2^(2^(s+k)) : ℕ) ≤ ((Finset.range k).lcm a)) → (∀ᶠ k in atTop, 0<g k) → ¬Tendsto (fun k => (a k:ℝ)/((2^(2^(s+k)) : ℕ):ℝ)) atTop (𝓝 1)
```

**`Erdos263.erdos_263.parts.i.R1.H2.R1.H2`** — [declaration 898084](https://wiki.lefttosolve.com/api/decl/898084).

(2^(2^rational) : ℕ) orbit whose choices lie on each side of the inverse remainder plus one infinitely often.

```lean
∀ r : ℚ, 0<r → ∀ s : ℕ, let D (t : ℚ) : ℕ := ⌊t⁻¹+3/2⌋₊ let F (t : ℚ) : ℚ := t-1/(D t:ℚ) let x (k : ℕ) := F^[k] r let a (k : ℕ) := D (x k) let g (k : ℕ) := (a k:ℝ)-1-(x k:ℝ)⁻¹ (∀ k, 0<x k) → Tendsto (fun k => (x k).num.natAbs) atTop atTop → Tendsto g atTop (𝓝 0) → Tendsto (fun k => ∑ i ∈ Finset.range k, g i) atTop atTop → (∀ C : ℕ, ∀ᶠ k in atTop, C*(2^(2^(s+k)) : ℕ) ≤ ((Finset.range k).lcm a)) → (∀ K : ℕ, ∃ k≥K, 0<g k) → (∀ K : ℕ, ∃ k≥K, g k<0) → ¬Tendsto (fun k => (a k:ℝ)/((2^(2^(s+k)) : ℕ):ℝ)) atTop (𝓝 1)
```

## Proof lead

Derive the exact recurrence relating reciprocal remainders, denominators a k, and errors g k. Compare accumulated errors with the double-exponential normalization; handle eventual positivity and infinitely recurring sign changes separately, keeping the lcm-growth assumption available. This is an unverified research lead; no computation or Lean proof was run for this dossier.

## Verification

Checked 2026-12-07 against wiki index `b5e5328b95fd573da1ae6e0464c7d6c0395b071f`. The wiki reported no existing dossier, and the repository destination was absent before writing. Upstream `main` revision `1e99b5a3aec37484f26b0f846707cc3bc7f14151` has no file at `proofs/Erdos263.erdos_263.parts.i.lean`, `proofs/Erdos263.erdos_263.parts.i.R1.H2.R1.H1.lean`, `proofs/Erdos263.erdos_263.parts.i.R1.H2.R1.H2.lean`. Evidence comprises the cached problem/declaration records, pinned reduction links, and the complete upstream proof-tree listing; full Lean source bodies were not downloaded or compiled. Pending submissions and desk availability were not checked. [Frontier](https://wiki.lefttosolve.com/api/frontier/Erdos263.erdos_263.parts.i)
