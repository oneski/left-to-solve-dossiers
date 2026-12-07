# Erdős Problem 345 — erdos 345

**Left to Solve ID** `Erdos345.erdos_345`

The problem concerns Erdős Problem 345 — erdos 345. The selected reduction isolates the precise obligations recorded below.

The root statement is:

```lean
theorem erdos_345 :
    {k : ℕ | 0 < k ∧ ∃ a b : ℕ, IsLeast (thresholds (kthPowers k)) a ∧
      IsLeast (thresholds (kthPowers (k + 1))) b ∧ b < a}.Infinite
``` [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/345.lean#L55) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos345.erdos_345)

## Reduction and accepted work

The linked reduction route derives the root only after all listed open inputs are supplied. It is not an unconditional proof of the problem. Indexed proved helpers include [PowerCompleteness345.erdos345_even_power_blocks](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/reductions/Erdos345.erdos_345.R1.lean#L163-L188): For each positive exponent, two translated families of even bases give sums that differ by the same positive even number.; [PowerCompleteness345.ER345.exists_seed_interval](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/reductions/Erdos345.erdos_345.R1.lean#L197-L248): Odd bases occupy all residues modulo the increment of the even-base sums.. [R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos345.erdos_345.R1.lean) → [R1.H1.R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos345.erdos_345.R1.H1.R1.lean) → [R1.H1.R1.H1.R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos345.erdos_345.R1.H1.R1.H1.R1.lean) → [R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos345.erdos_345.R1.H2.R1.lean)

Accepted proof files on this route include [R1.H1.R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Erdos345.erdos_345.R1.H1.R1.H2.lean), [R1.H2.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Erdos345.erdos_345.R1.H2.R1.H1.lean).

## Remaining Lean goal

- `Erdos345.erdos_345.R1.H1.R1.H1.R1.H1` · [Lean declaration 900109](https://wiki.lefttosolve.com/api/decl/900109).

```lean
∀ k m : ℕ, 0 < k → let L := Nat.log 2 k + 1 let T := 4 * L * k.divisors.card let P := (Nat.primesLE (k + 1)).filter (fun p => p - 1 ∣ k) 4 * L ^ 2 * m < P.card → ∃ x : ℕ, ∃ D : Finset ℕ, ∃ A : ℕ → ℕ, (∀ d ∈ D, 0 < d ∧ d ∣ k ∧ A d * x ≤ T * d) ∧ T * m < ∑ d ∈ D, (A d * d.totient / d - d.divisors.card) * ((Nat.primesLE x).filter (fun p => d ∣ p - 1)).card
```
- `Erdos345.erdos_345.R1.H1.R1.H1.R1.H2` · [Lean declaration 900110](https://wiki.lefttosolve.com/api/decl/900110).

```lean
∀ B : ℕ, ∃ k ≥ B, Real.exp ((23 / 50 : ℝ) * Real.log k / Real.log (Real.log k)) < (((Nat.primesLE (k + 1)).filter (fun p => p - 1 ∣ k)).card : ℝ)
```
- `Erdos345.erdos_345.R1.H2.R1.H2` · [Lean declaration 900124](https://wiki.lefttosolve.com/api/decl/900124).

```lean
(∀ J : ℕ, 0<J → ∃ (w : ℕ → ℕ) (a : ℝ), AntitoneOn w (Set.Iio J) ∧ (∑ i ∈ Finset.range J, w i) = J ∧ (∀ θ : ℝ, 0 ≤ a + ∑ i ∈ Finset.range J, (w i : ℝ)*Real.cos (((i+1:ℕ):ℝ)*θ)) ∧ a ≤ (2:ℝ)^32*(1+Real.log (J:ℝ))^5) → ∀ᶠ Y : ℕ in atTop, ∃ k N a L : ℕ, Y≤k ∧ k≤2*Y ∧ 0<k ∧ 2*k≤N+1 ∧ (N+1)^k≤L ∧ Real.log (max 1 (a:ℝ)) ≤ 512*(k:ℝ)*(1+Real.log (2*(k:ℝ)))^8 ∧ ∀ t≤L, ∃ S : Finset ℕ, (∀ i∈S, 0 < i ∧ i ≤ N) ∧ ∑ i∈S,i^k=a+t
```

## Proof lead

H1 needs a weighted count of primes in arithmetic progressions indexed by divisors of k; formalize the counting interchange first. H2 needs many primes with p-1 dividing a common k. H3 is conditional on nonnegative trigonometric polynomials and needs a separate subset-sum interval construction. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/Erdos345.erdos_345.lean`, `proofs/Erdos345.erdos_345.R1.H1.R1.H1.R1.H1.lean`, `proofs/Erdos345.erdos_345.R1.H1.R1.H1.R1.H2.lean`, `proofs/Erdos345.erdos_345.R1.H2.R1.H2.lean`. The checks cover the indexed declarations and exact proof paths. [Frontier](https://wiki.lefttosolve.com/api/frontier/Erdos345.erdos_345)
