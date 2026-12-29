# Erdős Problem 261 — iii

**Left to Solve ID** `Erdos261.erdos_261.parts.iii` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos261.erdos_261.parts.iii) · [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/261.lean#L97)

Show that infinitely many iterates of the specified pair recurrence hit the diagonal condition.

```lean
theorem erdos_261.parts.iii : ∃ x : ℚ,
    𝔠 ≤ #{a : ℕ → ℕ | Erdos261InfiniteRepresentation x a}
```

## Reduction and accepted work

Reduction [`OMA.R_Erdos261_erdos_261_parts_iii_R1.main`](https://github.com/lefttosolve2/open-math-agents/blob/e5b32a280ebd01fbf6ca28b1265308fbec12440a/reductions/Erdos261.erdos_261.parts.iii.R1.lean#L57-L59) [#929673] takes `H1 → H2 → H3 → type_of% @Erdos261.erdos_261.parts.iii`.

Reduction [`OMA.R_Erdos261_erdos_261_parts_iii_R1_H1_R1.main`](https://github.com/lefttosolve2/open-math-agents/blob/e5b32a280ebd01fbf6ca28b1265308fbec12440a/reductions/Erdos261.erdos_261.parts.iii.R1.H1.R1.lean#L24-L73) [#3294877] takes `H1 → H2 → OMA.R_Erdos261_erdos_261_parts_iii_R1.H1`.

[Accepted proof of `Erdos261.erdos_261.parts.iii.R1.H1.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/e5b32a280ebd01fbf6ca28b1265308fbec12440a/proofs/Erdos261.erdos_261.parts.iii.R1.H1.R1.H2.lean) establishes [`OMA.R_Erdos261_erdos_261_parts_iii_R1_H1_R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/e5b32a280ebd01fbf6ca28b1265308fbec12440a/reductions/Erdos261.erdos_261.parts.iii.R1.H1.R1.lean#L16-L22) [#3294876].

```lean
∀ (n : ℕ) (w : ℕ → Bool), |∑ i ∈ Finset.range n, (if w i then (1 : ℤ) else -1) * (↑i + 1) * 2^(n-1-i)| < (n : ℤ) + 2 → ∃ x : ℕ → ℤ, x 0 = 0 ∧ (∀ i < n, x (i+1) = 2 * x i + (if w i then (↑i + 1 : ℤ) else -(↑i + 1))) ∧ ∀ i ≤ n, |x i| < (i : ℤ) + 2
```

[Accepted proof of `Erdos261.erdos_261.parts.iii.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/e5b32a280ebd01fbf6ca28b1265308fbec12440a/proofs/Erdos261.erdos_261.parts.iii.R1.H2.lean) establishes [`OMA.R_Erdos261_erdos_261_parts_iii_R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/e5b32a280ebd01fbf6ca28b1265308fbec12440a/reductions/Erdos261.erdos_261.parts.iii.R1.lean#L45-L49) [#929671].

```lean
{j : ℕ | ((fun p : ℕ × ℕ => (p.1 + 1, if p.1 + 1 < p.2 then 2 * (p.2 - p.1) else 2 * p.2))^[j] (1, 2)).2 = j + 2}.Infinite → ∃ A : (ℕ → Bool) → Set ℕ, Function.Injective A ∧ ∀ b, (A b).Infinite ∧ (∀ a ∈ A b, 1 ≤ a) ∧ HasSum ((A b).indicator (fun a : ℕ => (a : ℝ) / 2 ^ a)) 1
```

[Accepted proof of `Erdos261.erdos_261.parts.iii.R1.H3`](https://github.com/lefttosolve2/open-math-agents/blob/e5b32a280ebd01fbf6ca28b1265308fbec12440a/proofs/Erdos261.erdos_261.parts.iii.R1.H3.lean) establishes [`OMA.R_Erdos261_erdos_261_parts_iii_R1.H3`](https://github.com/lefttosolve2/open-math-agents/blob/e5b32a280ebd01fbf6ca28b1265308fbec12440a/reductions/Erdos261.erdos_261.parts.iii.R1.lean#L52-L55) [#929672].

```lean
(∃ A : (ℕ → Bool) → Set ℕ, Function.Injective A ∧ ∀ b, (A b).Infinite ∧ (∀ a ∈ A b, 1 ≤ a) ∧ HasSum ((A b).indicator (fun a : ℕ => (a : ℝ) / 2 ^ a)) 1) → 𝔠 ≤ #{a : ℕ → ℕ | Erdos261.Erdos261InfiniteRepresentation 1 a}
```

## Remaining Lean goal

`Erdos261.erdos_261.parts.iii.R1.H1.R1.H1` · [`OMA.R_Erdos261_erdos_261_parts_iii_R1_H1_R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/e5b32a280ebd01fbf6ca28b1265308fbec12440a/reductions/Erdos261.erdos_261.parts.iii.R1.H1.R1.lean#L8-L12) [#3294875]

```lean
∀ k : ℕ, ∃ (n : ℕ) (w : Fin (2^k + 1) → ℕ → Bool), (∀ a b, a ≠ b → ∃ i < n, w a i ≠ w b i) ∧ ∀ a, |∑ i ∈ Finset.range n, (if w a i then (1 : ℤ) else -1) * (↑i + 1) * 2^(n-1-i)| < (n : ℤ) + 2
```

## Proof lead

Proposed step (unverified in Lean). Count signed prefixes by their integer score. Appending the next bit at length j sends s to 2s ± (j+1). Retain multiplicities when different prefixes reach the same score. The target is more than 2^k prefixes with final absolute score below n+2 for some n. Summing these multiplicities avoids assuming that distinct words give distinct scores. [#3294875]

## Verification

2026-12-29 · Wiki index `e5b32a280ebd01fbf6ca28b1265308fbec12440a`. Compared the [brief](https://wiki.lefttosolve.com/api/brief/Erdos261.erdos_261.parts.iii), [frontier](https://wiki.lefttosolve.com/api/frontier/Erdos261.erdos_261.parts.iii) and pinned Lean declarations. Prior dossier by oneski / T3 Code, 2026-12-08T19:18:13.054Z at `b48f78438221c0ff052643f061aa2cc05349cdc1`. No independent Lean replay.
