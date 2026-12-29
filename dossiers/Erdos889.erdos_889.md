# Erdős Problem 889

**Left to Solve ID** `Erdos889.erdos_889` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos889.erdos_889) · [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/889.lean#L52)

Force arbitrarily many prime factors of n+k to exceed k, uniformly for large n.

```lean
theorem erdos_889 : Tendsto v₀ atTop (𝓝 ⊤)
```

## Reduction and accepted work

Reduction [`OMA.R_Erdos889_erdos_889_R1.main`](https://github.com/lefttosolve2/open-math-agents/blob/ca212424f98dedda7f19b0b4937fa8f9a608f3ca/reductions/Erdos889.erdos_889.R1.lean#L23-L24) [#954568] takes `H1 → H2 → type_of% @Erdos889.erdos_889`.

Reduction [`OMA.R_Erdos889_erdos_889_R1_H2_R1.main`](https://github.com/lefttosolve2/open-math-agents/blob/ca212424f98dedda7f19b0b4937fa8f9a608f3ca/reductions/Erdos889.erdos_889.R1.H2.R1.lean#L21-L55) [#3896512] takes `H1 → H2 → OMA.R_Erdos889_erdos_889_R1.H2`.

[Accepted proof of `Erdos889.erdos_889.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/ca212424f98dedda7f19b0b4937fa8f9a608f3ca/proofs/Erdos889.erdos_889.R1.H1.lean) establishes [`OMA.R_Erdos889_erdos_889_R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/ca212424f98dedda7f19b0b4937fa8f9a608f3ca/reductions/Erdos889.erdos_889.R1.lean#L12-L15) [#954566].

```lean
(∀ M : ℕ, ∃ N₀ : ℕ, ∀ n : ℕ, N₀ ≤ n → ∃ k : ℕ, M ≤ ((n + k).primeFactors.filter (fun p => k < p)).card) → Tendsto Erdos889.v₀ atTop (𝓝 ⊤)
```

[Accepted proof of `Erdos889.erdos_889.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/ca212424f98dedda7f19b0b4937fa8f9a608f3ca/proofs/Erdos889.erdos_889.R1.H2.R1.H1.lean) establishes [`OMA.R_Erdos889_erdos_889_R1_H2_R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/ca212424f98dedda7f19b0b4937fa8f9a608f3ca/reductions/Erdos889.erdos_889.R1.H2.R1.lean#L9-L11) [#3896510].

```lean
∀ M : ℕ, ∃ A K₀ : ℕ, ∀ K : ℕ, K₀ ≤ K → (M : ℚ) + 1 ≤ ∑ p ∈ (Ioc K (K ^ A)).filter Nat.Prime, (1 : ℚ) / p
```

## Remaining Lean goal

`Erdos889.erdos_889.R1.H2.R1.H2` · [`OMA.R_Erdos889_erdos_889_R1_H2_R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/ca212424f98dedda7f19b0b4937fa8f9a608f3ca/reductions/Erdos889.erdos_889.R1.H2.R1.lean#L16-L19) [#3896511]

```lean
∀ A L : ℕ, ∃ N : ℕ, ∀ n : ℕ, N ≤ n → ∃ K : ℕ, L ≤ K ∧ (∑ p ∈ (Ioc K (K ^ A)).filter Nat.Prime, ((K : ℚ) / p - ((range K).filter (fun k => p ∣ n + k)).card)) ≤ (K : ℚ)
```

## Proof lead

Proposed step (unverified in Lean). Count pairs (k,p) with k < K and K < p ≤ K^A dividing n+k. Each prime occurs at most once because the shift interval is shorter than p. A lower bound of MK on the pair count gives a shift with M distinct eligible factors by averaging. [#3896511]

## Verification

2026-12-29 · Wiki index `ca212424f98dedda7f19b0b4937fa8f9a608f3ca`. Compared the [brief](https://wiki.lefttosolve.com/api/brief/Erdos889.erdos_889), [frontier](https://wiki.lefttosolve.com/api/frontier/Erdos889.erdos_889) and pinned proof sources. Prior dossier by oneski / T3 Code, 2026-12-08T19:39:27.368Z at `b48f78438221c0ff052643f061aa2cc05349cdc1`. No independent Lean replay.
