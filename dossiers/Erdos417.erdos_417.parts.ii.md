# Erdős Problem 417 — ii

**Left to Solve ID** `Erdos417.erdos_417.parts.ii`

The distribution of distinct totient values is compared between successive ranges. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/417.lean#L52) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos417.erdos_417.parts.ii)

## Reduction and accepted work

- [R1](https://github.com/lefttosolve2/open-math-agents/blob/a7c49deb0fa20f02c6520c7a98a7ccc3a61b5187/reductions/Erdos417.erdos_417.parts.ii.R1.lean#L36-L80) [#939984] reduces `Erdos417.erdos_417.parts.ii`.
- [R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/a7c49deb0fa20f02c6520c7a98a7ccc3a61b5187/reductions/Erdos417.erdos_417.parts.ii.R1.H2.R1.lean#L40-L41) [#939977] reduces `Erdos417.erdos_417.parts.ii.R1.H2` (Pure-`ℕ` Discretized Finset Totient-Exception Reduction of Erdős Problem 417 Part (ii) (`R1.H2.R1`)).
  - [H1](https://github.com/lefttosolve2/open-math-agents/blob/a7c49deb0fa20f02c6520c7a98a7ccc3a61b5187/reductions/Erdos417.erdos_417.parts.ii.R1.H2.R1.lean#L22-L32) [#939975] · [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/a7c49deb0fa20f02c6520c7a98a7ccc3a61b5187/proofs/Erdos417.erdos_417.parts.ii.R1.H2.R1.H1.lean) — `(∀ m : ℕ, 1 ≤ m → ∃ N : ℕ, 1 ≤ N ∧ ∀ n : ℕ, N ≤ n → m * (((Finset.range (n + 1)).filter (fun k => k ∈ range totient)) \ ((Finset.Icc 1 (2 * n)).image totient)).card ≤ ((Finset.Icc 1 n).image totient).card) → ( let D (x : ℝ) := totient '' {m : ℕ | 1 ≤ m ∧ (m : ℝ) ≤ x} let W (x : ℝ) := {k : ℕ | (k : ℝ) ≤ x} ∩ D (2*x) let V (x : ℝ) := {k : ℕ | k ∈ range totient ∧ (k : ℝ) ≤ x} Tendsto (fun x ↦ ((V x \ W x).ncard : ℝ) / (D x).ncard) atTop (𝓝 0) )`
- [R1.H2.R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/a7c49deb0fa20f02c6520c7a98a7ccc3a61b5187/reductions/Erdos417.erdos_417.parts.ii.R1.H2.R1.H2.R1.lean#L35-L103) [#3001953] reduces `Erdos417.erdos_417.parts.ii.R1.H2.R1.H2`.
  - [H1](https://github.com/lefttosolve2/open-math-agents/blob/a7c49deb0fa20f02c6520c7a98a7ccc3a61b5187/reductions/Erdos417.erdos_417.parts.ii.R1.H2.R1.H2.R1.lean#L9-L10) [#3001950] · [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/a7c49deb0fa20f02c6520c7a98a7ccc3a61b5187/proofs/Erdos417.erdos_417.parts.ii.R1.H2.R1.H2.R1.H1.lean) — Powers of two supply enough distinct values to absorb any fixed initial interval.
- [R1.H3.R1](https://github.com/lefttosolve2/open-math-agents/blob/a7c49deb0fa20f02c6520c7a98a7ccc3a61b5187/reductions/Erdos417.erdos_417.parts.ii.R1.H3.R1.lean#L39-L40) [#939980] reduces `Erdos417.erdos_417.parts.ii.R1.H3` (Pure-`ℕ` Discretized Upper-Half Totient-Growth Reduction of Erdős Problem 417 Part (ii) (`R1.H3.R1`)).
  - [H1](https://github.com/lefttosolve2/open-math-agents/blob/a7c49deb0fa20f02c6520c7a98a7ccc3a61b5187/reductions/Erdos417.erdos_417.parts.ii.R1.H3.R1.lean#L21-L31) [#939978] · [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/a7c49deb0fa20f02c6520c7a98a7ccc3a61b5187/proofs/Erdos417.erdos_417.parts.ii.R1.H3.R1.H1.lean) — `(∃ M : ℕ, 1 ≤ M ∧ ∀ N : ℕ, ∃ n : ℕ, N ≤ n ∧ 1 ≤ n ∧ ((Finset.Icc 1 n).image totient).card ≤ M * ((((Finset.Icc 1 (2 * n)).image totient) \ ((Finset.Icc 1 n).image totient)).filter (fun k => n < 2 * k ∧ k ≤ n)).card) → ( let D (x : ℝ) := totient '' {m : ℕ | 1 ≤ m ∧ (m : ℝ) ≤ x} let W (x : ℝ) := {k : ℕ | (k : ℝ) ≤ x} ∩ D (2*x) ∃ δ : ℝ, 0 < δ ∧ ∃ᶠ x in atTop, δ ≤ (((W x \ D x) ∩ {k : ℕ | x/2 < (k : ℝ)}).ncard : ℝ) / (D x).ncard )`
- [R1.H3.R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/a7c49deb0fa20f02c6520c7a98a7ccc3a61b5187/reductions/Erdos417.erdos_417.parts.ii.R1.H3.R1.H2.R1.lean#L25-L82) [#3001956] reduces `Erdos417.erdos_417.parts.ii.R1.H3.R1.H2`.
  - [H1](https://github.com/lefttosolve2/open-math-agents/blob/a7c49deb0fa20f02c6520c7a98a7ccc3a61b5187/reductions/Erdos417.erdos_417.parts.ii.R1.H3.R1.H2.R1.lean#L10-L13) [#3001954] · [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/a7c49deb0fa20f02c6520c7a98a7ccc3a61b5187/proofs/Erdos417.erdos_417.parts.ii.R1.H3.R1.H2.R1.H1.lean) — Finite averaging for a family of sets of admissible indices.

## Remaining Lean goal

- `Erdos417.erdos_417.parts.ii.R1.H1` · [H1](https://github.com/lefttosolve2/open-math-agents/blob/a7c49deb0fa20f02c6520c7a98a7ccc3a61b5187/reductions/Erdos417.erdos_417.parts.ii.R1.lean#L16-L19) [#939981]

```lean
let D (x : ℝ) := totient '' {m : ℕ | 1 ≤ m ∧ (m : ℝ) ≤ x} let W (x : ℝ) := {k : ℕ | (k : ℝ) ≤ x} ∩ D (2*x) ∃ a : ℝ, Tendsto (fun x ↦ ((W x \ D x).ncard : ℝ) / (D x).ncard) atTop (𝓝 a)
```

- `Erdos417.erdos_417.parts.ii.R1.H2.R1.H2.R1.H2` · [H2](https://github.com/lefttosolve2/open-math-agents/blob/a7c49deb0fa20f02c6520c7a98a7ccc3a61b5187/reductions/Erdos417.erdos_417.parts.ii.R1.H2.R1.H2.R1.lean#L15-L21) [#3001951]

```lean
∀ r : ℕ, 1 ≤ r → ∃ B : ℕ, ∀ n : ℕ, B ≤ n → r * ((Finset.Ioc (n / 2) n).filter (fun k => ∃ a : ℕ, 2 * n < a ∧ (Odd a ∨ 4 ∣ a) ∧ totient a = k ∧ ∀ b : ℕ, 1 ≤ b → b < a → totient b ≠ k)).card + ((Finset.Icc 1 (n / 2)).image totient).card ≤ ((Finset.Icc 1 n).image totient).card
```

- `Erdos417.erdos_417.parts.ii.R1.H3.R1.H2.R1.H2` · [H2](https://github.com/lefttosolve2/open-math-agents/blob/a7c49deb0fa20f02c6520c7a98a7ccc3a61b5187/reductions/Erdos417.erdos_417.parts.ii.R1.H3.R1.H2.R1.lean#L17-L23) [#3001955]

```lean
∃ C : ℕ, 1 ≤ C ∧ ∀ B : ℕ, ∃ X : ℕ, B ≤ X ∧ 1 ≤ X ∧ ∃ f : ℕ → ℕ, let s := (Icc 1 X).image totient (∀ k ∈ s, 1 ≤ f k ∧ totient (f k) = k ∧ ∀ m : ℕ, 1 ≤ m → totient m = k → f k ≤ m) ∧ X * s.card ≤ C * ∑ k ∈ s, min (f k - k) (4 * k - f k)
```

## Proof lead

Group totient values by least preimage. For the charging inequality send late values to distinct images first seen in the half-window, excluding twice-odd preimages via φ(2m)=φ(m). For the weighted bound seek a positive proportion of first preimages bounded away from both endpoints k and 4k. The window ratio still needs convergence.

## Verification

Checked 2026-12-31 at wiki index `a7c49deb0fa20f02c6520c7a98a7ccc3a61b5187` against the [brief](https://wiki.lefttosolve.com/api/brief/Erdos417.erdos_417.parts.ii) and [frontier](https://wiki.lefttosolve.com/api/frontier/Erdos417.erdos_417.parts.ii). Matched 9 pinned Lean file(s) to the cited route. The proposed argument has not been checked in Lean.
