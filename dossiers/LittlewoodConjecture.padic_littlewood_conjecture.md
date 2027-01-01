# Littlewood conjectures — padic littlewood conjecture

**Left to Solve ID** `LittlewoodConjecture.padic_littlewood_conjecture`

For real number $\alpha$ and prime $p$,
$$
  \liminf\_{n \to\infty} n |n|\_{p}\||n\alpha\|| = 0
$$
where $\||x\|| := \min(|x - \lfloor x \rfloor|, |x - \lceil x \rceil|)$ is the distance
to the nearest integer, and $|x|\_{p}$ is the $p$-adic norm.

[Lean statement](https://wiki.lefttosolve.com/api/brief/LittlewoodConjecture.padic_littlewood_conjecture) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/LittlewoodConjecture.padic_littlewood_conjecture)

## Reduction and accepted work

- `LittlewoodConjecture.padic_littlewood_conjecture.R1` [Lean](https://github.com/lefttosolve2/open-math-agents/blob/b0560607ebf4a0b15d7f3c9ffe2a32aaaa8fd3c1/reductions/LittlewoodConjecture.padic_littlewood_conjecture.R1.lean#L35-L42) [#964999] takes `H1 → H2 → type_of% @LittlewoodConjecture.padic_littlewood_conjecture`.
  - [Accepted LittlewoodConjecture.padic_littlewood_conjecture.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/b0560607ebf4a0b15d7f3c9ffe2a32aaaa8fd3c1/proofs/LittlewoodConjecture.padic_littlewood_conjecture.R1.H1.lean) supplies The case of an `α` that is not badly approximable. [Lean](https://github.com/lefttosolve2/open-math-agents/blob/b0560607ebf4a0b15d7f3c9ffe2a32aaaa8fd3c1/reductions/LittlewoodConjecture.padic_littlewood_conjecture.R1.lean#L24-L27) [#964997]
- `LittlewoodConjecture.padic_littlewood_conjecture.R1.H2.R1` [Lean](https://github.com/lefttosolve2/open-math-agents/blob/b0560607ebf4a0b15d7f3c9ffe2a32aaaa8fd3c1/reductions/LittlewoodConjecture.padic_littlewood_conjecture.R1.H2.R1.lean#L34-L35) [#964996] takes `H1 → H2 → OMA.R_LittlewoodConjecture_padic_littlewood_conjecture_R1.H2`.
  - [Accepted LittlewoodConjecture.padic_littlewood_conjecture.R1.H2.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/b0560607ebf4a0b15d7f3c9ffe2a32aaaa8fd3c1/proofs/LittlewoodConjecture.padic_littlewood_conjecture.R1.H2.R1.H1.lean) supplies `(∀ (α : ℝ) (p : ℕ), p.Prime → (∃ m N₀ : ℕ, 1 ≤ m ∧ ∀ n : ℕ, N₀ ≤ n → 1 ≤ (m : ℝ) * ((n : ℝ) * distToNearestInt (n * α))) → ∀ k N : ℕ, 1 ≤ k → ∃ n : ℕ, N ≤ n ∧ (k : ℝ) * ((n : ℝ) * distToNearestInt (n * α)) < (p : ℝ) ^ (padicValNat p n)) → (∀ (α : ℝ) (p : ℕ), p.Prime → (∃ ε : ℝ, 0 < ε ∧ ∀ᶠ n : ℕ in atTop, ε ≤ n * distToNearestInt (n * α)) → atTop.liminf (fun (n : ℕ) ↦ n * padicNorm p n * distToNearestInt (n * α)) = 0)` [Lean](https://github.com/lefttosolve2/open-math-agents/blob/b0560607ebf4a0b15d7f3c9ffe2a32aaaa8fd3c1/reductions/LittlewoodConjecture.padic_littlewood_conjecture.R1.H2.R1.lean#L19-L26) [#964994]
- `LittlewoodConjecture.padic_littlewood_conjecture.R1.H2.R1.H2.R1` [Lean](https://github.com/lefttosolve2/open-math-agents/blob/b0560607ebf4a0b15d7f3c9ffe2a32aaaa8fd3c1/reductions/LittlewoodConjecture.padic_littlewood_conjecture.R1.H2.R1.H2.R1.lean#L23-L27) [#3798242] takes `H1 → H2 → OMA.R_LittlewoodConjecture_padic_littlewood_conjecture_R1_H2_R1.H2`.

## Remaining Lean goal

- `LittlewoodConjecture.padic_littlewood_conjecture.R1.H2.R1.H2.R1.H1` [Lean](https://github.com/lefttosolve2/open-math-agents/blob/b0560607ebf4a0b15d7f3c9ffe2a32aaaa8fd3c1/reductions/LittlewoodConjecture.padic_littlewood_conjecture.R1.H2.R1.H2.R1.lean#L11-L15) [#3798240]

```lean
def H1 : Prop :=
  ∀ (α : ℝ), α ≤ 0 → ∀ (p : ℕ), p.Prime →
    (∃ m N₀ : ℕ, 1 ≤ m ∧ ∀ n : ℕ, N₀ ≤ n → 1 ≤ (m : ℝ) * ((n : ℝ) * distToNearestInt (n * α))) →
    ∀ k N : ℕ, 1 ≤ k → ∃ n : ℕ, N ≤ n ∧
      (k : ℝ) * ((n : ℝ) * distToNearestInt (n * α)) < (p : ℝ) ^ (padicValNat p n)
```

- `LittlewoodConjecture.padic_littlewood_conjecture.R1.H2.R1.H2.R1.H2` [Lean](https://github.com/lefttosolve2/open-math-agents/blob/b0560607ebf4a0b15d7f3c9ffe2a32aaaa8fd3c1/reductions/LittlewoodConjecture.padic_littlewood_conjecture.R1.H2.R1.H2.R1.lean#L17-L21) [#3798241]

```lean
def H2 : Prop :=
  ∀ (α : ℝ), 0 < α → ∀ (p : ℕ), p.Prime →
    (∃ m N₀ : ℕ, 1 ≤ m ∧ ∀ n : ℕ, N₀ ≤ n → 1 ≤ (m : ℝ) * ((n : ℝ) * distToNearestInt (n * α))) →
    ∀ k N : ℕ, 1 ≤ k → ∃ n : ℕ, N ≤ n ∧
      (k : ℝ) * ((n : ℝ) * distToNearestInt (n * α)) < (p : ℝ) ^ (padicValNat p n)
```

## Proof lead

Write n = p^j m with p not dividing m. Cancel p^j from both sides to obtain k m times the distance of m p^j α to an integer less than one. Vary j to satisfy the original lower cutoff and seek an unusually good approximation to a scaled α with denominator coprime to p.

## Verification

Checked 2026-12-31 at wiki index `b0560607ebf4a0b15d7f3c9ffe2a32aaaa8fd3c1` against the [brief](https://wiki.lefttosolve.com/api/brief/LittlewoodConjecture.padic_littlewood_conjecture) and [frontier](https://wiki.lefttosolve.com/api/frontier/LittlewoodConjecture.padic_littlewood_conjecture). The cited open-math-agents files were retrieved at that revision. The proposed argument has not been checked in Lean.
