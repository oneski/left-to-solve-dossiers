# Ben Green's Open Problem 17 — i

**Left to Solve ID** `Green17.green_17.parts.i`

Estimate the maximum density avoiding ternary progressions with nonzero binary difference. [#3254859]

[Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/GreensOpenProblems/17.lean#L101) · [Wiki](https://wiki.lefttosolve.com/problem/Green17.green_17.parts.i)

## Reduction and accepted work

[OMA.solution](https://github.com/lefttosolve2/open-math-agents/blob/e34b8236d24dbdc79db6aae53a3fdc11c6303125/proofs/Green17.green_17.parts.i.lean#L696-L713) [#3254859] is indexed as proved. Its target is the root statement.

```lean
theorem green_17.parts.i :
    (fun n : ℕ ↦ (maxFree n : ℝ) / 3 ^ n) =Θ[atTop] green_17.parts.i.answer
```

Audit the final application against the exact upstream declaration. If the proof takes an answer equality as an input, instantiate that parameter before using the conclusion.

## Remaining Lean goal

No required leaf appears in the frontier for `Green17.green_17.parts.i`. The index records a direct resolution [#3254859].

## Proof lead

Unverified proof or audit lead

Suggested proof audit (unverified). Slice by the last coordinate. A difference ending in zero stays in one slice, while a difference ending in one cycles through all three. Track both cases before normalizing by the ambient size. [#3254859]

## Verification

No failure reports were indexed for the root or the required leaves at review.

Checked 2026-12-27 against wiki index `e34b8236d24dbdc79db6aae53a3fdc11c6303125` using the current brief, frontier and pinned declarations. The proposed steps have not been Lean-checked.
