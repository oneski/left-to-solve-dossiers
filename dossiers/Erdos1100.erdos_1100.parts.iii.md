# Erdős Problem 1100 — iii

**Left to Solve ID** `Erdos1100.erdos_1100.parts.iii`

Determine the growth of the maximum divisor statistic on squarefree numbers with k prime factors. [#3686988]

[Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/1100.lean#L119) · [Wiki](https://wiki.lefttosolve.com/problem/Erdos1100.erdos_1100.parts.iii)

## Reduction and accepted work

[OMA.solution](https://github.com/lefttosolve2/open-math-agents/blob/e34b8236d24dbdc79db6aae53a3fdc11c6303125/proofs/Erdos1100.erdos_1100.parts.iii.lean#L1265-L1269) [#3686988] is indexed as proved. Its target is the root statement.

```lean
theorem erdos_1100.parts.iii :
    (fun k : ℕ ↦ (g k : ℝ)) =Θ[atTop] erdos_1100.parts.iii.answer
```


A local auxiliary result available in the proof file is [DivisorAtlas.PrimeList.count](https://github.com/lefttosolve2/open-math-agents/blob/e34b8236d24dbdc79db6aae53a3fdc11c6303125/proofs/Erdos1100.erdos_1100.parts.iii.lean#L477-L539) [#3686987].

```lean
{p : I → ℕ} (hp : PrimeList p) : Erdos1100.tauPerp (product p univ) = (gaps (product p)).card
```

Audit the final application against the exact upstream declaration. If the proof takes an answer equality as an input, instantiate that parameter before using the conclusion.

## Remaining Lean goal

No required leaf appears in the frontier for `Erdos1100.erdos_1100.parts.iii`. The index records a direct resolution [#3686988].

## Proof lead

Unverified proof or audit lead

Suggested proof audit (unverified). Translate divisors into subsets of the prime support. Prove upper and lower comparisons with the answer function using constants independent of k and verify that a lower-bound family really has k distinct factors. [#3686988]

## Verification

No failure reports were indexed for the root or the required leaves at review.

Checked 2026-12-27 against wiki index `e34b8236d24dbdc79db6aae53a3fdc11c6303125` using the current brief, frontier and pinned declarations. The proposed steps have not been Lean-checked.
