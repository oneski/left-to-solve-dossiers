# Can a prime $p$ satisfy $2^{p-1} \equiv 1 \pmod{p^2}$ and $3^{p-1} \equiv 1 \pmod{p^2}$? — isMirimanoffPrime iff

**Left to Solve ID** `WieferichMirimanoffPrime.isMirimanoffPrime_iff`

Are 11 and 1006003 the only Mirimanoff primes in base three? [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/WieferichMirimanoffPrime.lean#L59) [#3629920] · [Wiki problem](https://wiki.lefttosolve.com/api/problem/WieferichMirimanoffPrime.isMirimanoffPrime_iff)

## Reduction and accepted work

- `WieferichMirimanoffPrime.isMirimanoffPrime_iff.R2` applies [`OMA.R_WieferichMirimanoffPrime_isMirimanoffPrime_iff_R2.main`](https://github.com/lefttosolve2/open-math-agents/blob/a7c49deb0fa20f02c6520c7a98a7ccc3a61b5187/reductions/WieferichMirimanoffPrime.isMirimanoffPrime_iff.R2.lean#L148-L183) [#3629920] with dependencies `H1 → H2 → type_of% @WieferichMirimanoffPrime.isMirimanoffPrime_iff`.

## Remaining Lean goal

`WieferichMirimanoffPrime.isMirimanoffPrime_iff.R2.H1` · [`OMA.R_WieferichMirimanoffPrime_isMirimanoffPrime_iff_R2.H1`](https://github.com/lefttosolve2/open-math-agents/blob/a7c49deb0fa20f02c6520c7a98a7ccc3a61b5187/reductions/WieferichMirimanoffPrime.isMirimanoffPrime_iff.R2.lean#L18-L20) [#3629911]

```lean
∀ n : ℕ, 5 < n → n ≠ 1006002 → (n + 1).Prime → ¬ ((n : ℤ) + 1) ^ 2 ∣ eval 3 (cyclotomic n ℤ)
```

`WieferichMirimanoffPrime.isMirimanoffPrime_iff.R2.H2` · [`OMA.R_WieferichMirimanoffPrime_isMirimanoffPrime_iff_R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/a7c49deb0fa20f02c6520c7a98a7ccc3a61b5187/reductions/WieferichMirimanoffPrime.isMirimanoffPrime_iff.R2.lean#L23-L25) [#3629912]

```lean
∀ n p : ℕ, 5 < n → p.Prime → 2 * n < p → ¬ (p : ℤ) ^ 2 ∣ eval 3 (cyclotomic n ℤ)
```

## Proof lead

Split cyclotomic divisibility by whether the prime is n+1 or exceeds twice n. Reduce the second-power test to a lift of the cyclotomic value from modulo p to modulo p². The order condition alone only detects the first factor of p. A uniform exclusion must retain the exceptional index in the first branch. [#3629911] [#3629912]

## Verification

2026-12-31 · Wiki index `a7c49deb0fa20f02c6520c7a98a7ccc3a61b5187`. The [frontier](https://wiki.lefttosolve.com/api/frontier/WieferichMirimanoffPrime.isMirimanoffPrime_iff) selects 2 open input(s). Only the declarations on this route were checked. The linked indexed declarations and brief supply the statements and statuses. No independent Lean replay or upstream main check. The proposed argument remains unverified. [#3629920]
