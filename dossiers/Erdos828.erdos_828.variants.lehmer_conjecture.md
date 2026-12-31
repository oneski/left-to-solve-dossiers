# Erdős Problem 828 — lehmer conjecture

**Left to Solve ID** `Erdos828.erdos_828.variants.lehmer_conjecture`

Show that an integer n greater than one with φ(n) dividing n−1 must be prime. [Lean reduction referencing the root](https://github.com/lefttosolve2/open-math-agents/blob/d8814bb31c2cae743ba6c8ef017815908d8094db/reductions/Erdos828.erdos_828.variants.lehmer_conjecture.R2.lean#L37-L48) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos828.erdos_828.variants.lehmer_conjecture)

## Reduction and accepted work

- [`Erdos828.erdos_828.variants.lehmer_conjecture.R2`](https://github.com/lefttosolve2/open-math-agents/blob/d8814bb31c2cae743ba6c8ef017815908d8094db/reductions/Erdos828.erdos_828.variants.lehmer_conjecture.R2.lean#L37-L48) [#953674] takes `H1 → H2` to `Erdos828.erdos_828.variants.lehmer_conjecture`.

Solved inputs on this route

- [`Erdos828.erdos_828.variants.lehmer_conjecture.R2.H1`](https://github.com/lefttosolve2/open-math-agents/blob/d8814bb31c2cae743ba6c8ef017815908d8094db/proofs/Erdos828.erdos_828.variants.lehmer_conjecture.R2.H1.lean) [#953672] supplies `∀ n : ℕ, 1 < n → ¬ n.Prime → n.primeFactors.card ≤ 7 → ¬ (Nat.totient n ∣ n - 1)`.

## Remaining Lean goal

[`Erdos828.erdos_828.variants.lehmer_conjecture.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/d8814bb31c2cae743ba6c8ef017815908d8094db/reductions/Erdos828.erdos_828.variants.lehmer_conjecture.R2.lean#L34-L35) [#953673] · [Declaration](https://wiki.lefttosolve.com/api/decl/953673)

```lean
∀ n : ℕ, 1 < n → 8 ≤ n.primeFactors.card → Nat.totient n ∣ n - 1 → n.Prime
```

## Proof lead

Assume a composite solution. If p² divides n then p divides φ(n), contradicting p∣n and φ(n)∣n−1. Thus n is squarefree. For distinct prime factors p,q exclude p∣q−1 similarly. Seek a contradiction by combining this restriction with integrality of (n−1)/∏(p−1) for at least eight factors.

## Verification

Checked 2026-12-31 at wiki index `d8814bb31c2cae743ba6c8ef017815908d8094db` against the [brief](https://wiki.lefttosolve.com/api/brief/Erdos828.erdos_828.variants.lehmer_conjecture), [frontier](https://wiki.lefttosolve.com/api/frontier/Erdos828.erdos_828.variants.lehmer_conjecture) and indexed declarations and file paths. The lead is unverified. No Lean replay, independent main-branch check, pending submission search or desk check was performed.
