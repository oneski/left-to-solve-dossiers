# Twin prime conjecture

**Left to Solve ID** `TwinPrimes.twin_primes`

Are there infinitely many primes p such that p + 2 is prime?

[Wiki problem](https://wiki.lefttosolve.com/api/problem/TwinPrimes.twin_primes) · [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/TwinPrimes.lean#L37).

## Reduction and accepted work

- [TwinPrimes.twin_primes.R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/TwinPrimes.twin_primes.R1.lean) — Twin Prime Conjecture via Selberg Divisor-Sieve Moments on `{0, 2}`. Its checked implication is `H1 → H2 → type_of% @TwinPrimes.twin_primes`; it composes hypotheses and is not a proof of the open input.
- [TwinPrimes.twin_primes.R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/TwinPrimes.twin_primes.R1.H2.R1.lean) — Explicit Product, Residue-Count, and Odd-Parity Sieve Reduction of Twin Primes. Its checked implication is `H1 → H2 → OMA.R_TwinPrimes_twin_primes_R1.H2`; it composes hypotheses and is not a proof of the open input.
- Accepted sibling [TwinPrimes.twin_primes.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/TwinPrimes.twin_primes.R1.H1.lean): Unconditional Selberg divisor-sieve second moment for `{0, 2}` with positive Hardy–Littlewood
twin-prime constant `S2`.
- Accepted sibling [TwinPrimes.twin_primes.R1.H2.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/TwinPrimes.twin_primes.R1.H2.R1.H1.lean): Prop := (∃ r : ℝ, 0 < r ∧ r < 1 / 4 ∧ ∃ l k : ℕ, 0 < l ∧ let R (N : ℕ) : ℝ := (N : ℝ) ^ r let w (N n : ℕ) : ℝ := ((∑ d ∈ (Icc 1 ⌊R N⌋₊).filter (fun d => d ∣ n * (n + 2)), (μ d : ℝ) * (log (R N / d)) ^ (2 + l)) / (Nat.factorial (2 + l) : ℝ)) ^ 2 let C (N : ℕ) : ℝ := (N : ℝ) * (log (R N)) ^ (2 + 2 * l) * (Nat.choose (2 * l) l : ℝ) / (Nat.factorial (2 + 2 * l) : ℝ) let S2 : ℝ := ∏' p : Nat.Primes, (1 - (if (p : ℕ) = 2 then (1 : ℝ) else 2) / (p : ℝ)) / (1 - 1 / (p : ℝ)) ^ 2 ∀ M : ℕ, ∃ N : ℕ, max M 2 ≤ N ∧ (S2 + 1 / ((k : ℝ) + 1)) * C N * log (N :…

## Remaining Lean goal

[Exact Lean declaration](https://wiki.lefttosolve.com/api/decl/949458)

**`TwinPrimes.twin_primes.R1.H2.R1.H2`** — [pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/TwinPrimes.twin_primes.R1.H2.R1.lean#L51-L65) (`OMA.R_TwinPrimes_twin_primes_R1_H2_R1.H2`).

```lean
∃ r : ℝ, 0 < r ∧ r < 1 / 4 ∧ ∃ l k : ℕ, 0 < l ∧ let R (N : ℕ) : ℝ := (N : ℝ) ^ r let w (N n : ℕ) : ℝ := ((∑ d ∈ (Icc 1 ⌊R N⌋₊).filter (fun d => d ∣ n * (n + 2)), (μ d : ℝ) * (log (R N / d)) ^ (2 + l)) / (Nat.factorial (2 + l) : ℝ)) ^ 2 let C (N : ℕ) : ℝ := (N : ℝ) * (log (R N)) ^ (2 + 2 * l) * (Nat.choose (2 * l) l : ℝ) / (Nat.factorial (2 + 2 * l) : ℝ) let S2 : ℝ := ∏' p : Nat.Primes, (1 - (if (p : ℕ) = 2 then (1 : ℝ) else 2) / (p : ℝ)) / (1 - 1 / (p : ℝ)) ^ 2 ∀ M : ℕ, ∃ N : ℕ, max M 2 ≤ N ∧ (S2 + 1 / ((k : ℝ) + 1)) * C N * log (N : ℝ) ≤ ∑ n ∈ (Ioc N (2 * N)).filter (fun n => n % 2 = 1), ((if n.Prime then log (n : ℝ) else 0) + (if (n + 2).Prime then log ((n + 2 : ℕ) : ℝ) else 0)) * w N n
```

The supplied frontier reports no ready reuse proof for this leaf. No adapted `OMA.solution` was proposed or downloaded, and `oma.sh check` was not run.

## Proof lead

Isolate the displayed prime-weighted second moment and compare it with the corresponding total sieve mass C N. The required positive surplus 1/(k+1) must hold at arbitrarily large N with fixed parameters r,l,k; ordinary upper-bound sieve estimates do not provide this. This is a conjectural analytic lead. This is a proposed route, not a verified proof or a checked published-result match.

## Verification

Checked 2026-12-07. Wiki index `5f302851fdad06232e043f894cce5cc07b09bb80` (built 2026-12-07T18:41:45.201Z); formal-conjectures source revision `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. The wiki dossier endpoint returned no dossier; no local dossier existed when this file was created. Used the shared throttled `get.py` for dossier and problem records.

Upstream main snapshot `ebe92f25d4dfa0bcc7c365c3b9db0f980e670b95`: checked exact paths `proofs/TwinPrimes.twin_primes.lean`, `proofs/TwinPrimes.twin_primes.R1.H2.R1.H2.lean` against the supplied proofs-tree listing; none was present. This is a path-presence check, not a source compilation or a pending-submission audit. Problem record returned 100 of 209 declarations; pinned declaration records above are the evidence used where full Lean sources were not downloaded. Desk availability and pending submissions were not checked.
