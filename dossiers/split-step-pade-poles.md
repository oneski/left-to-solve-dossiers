# Padé poles for a split-step square-root exponential

**Left to Solve ID** `split-step-pade-poles`

Let `t > 0` and let `p, q` be complex polynomials of degree at most `n` with `q(0) = 1` and `q(z) exp(i t (√(1+z) − 1)) − p(z) = O(z^{2n+1})` as `z → 0`. The formal statement is that every zero of `q` has strictly negative imaginary part.

[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/3d785b59e5a4c47d7367f0f2351f300bf340549e/statements/split-step-pade-poles.lean#L18-L23) · [Wiki problem](https://wiki.lefttosolve.com/problem/split-step-pade-poles) · [Wiki declaration](https://wiki.lefttosolve.com/api/decl/3232063)

## Reduction and accepted work

Indexed files: `statements/split-step-pade-poles.lean`, `proofs/split-step-pade-poles.lean`. No reduction. Frontier: `openNeeded=0`, `settled=True`. The docstring specifies the principal square root. Supporting lemmas include `SplitStep.V_exists` [#3228520] and `SplitStep.data` [#3228533].

`OMA.solution` [#3228568] is proved.

## Remaining Lean goal

No open leaf remains. `OMA.S_split_step_pade_poles.main` [#3232063] is indexed `solved`:

```lean
∀ (t : ℝ) (ht : 0 < t) (n : ℕ) (p q : ℂ[X]) (hp : p.natDegree ≤ n) (hq : q.natDegree ≤ n) (hq0 : q.eval 0 = 1) (hpade : (fun z : ℂ => q.eval z * Complex.exp (Complex.I * (t : ℂ) * ((1 + z) ^ (1 / 2 : ℂ) - 1)) - p.eval z) =O[𝓝 0] fun z : ℂ => z ^ (2 * n + 1)), ∀ c : ℂ, q.eval c = 0 → c.im < 0
```

## Proof lead

The root is already proved. Reuse should keep `q(0) = 1` and the Padé order `2n+1`. This draft did not recompile the proof.

## Verification

Checked 2026-12-23 against wiki index `f7239b762482fd2a64e09494420a69cd03eea23d` (built `2026-12-24T02:52:21.687Z`). Upstream commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. Declaration URLs pointed at blob `3d785b59e5a4c47d7367f0f2351f300bf340549e`. Indexed files: `statements/split-step-pade-poles.lean`, `proofs/split-step-pade-poles.lean`. `GET /api/dossier/split-step-pade-poles` returned HTTP 404. Failure reports: 0. No Lean compilation and no `oma.sh check`. This file is a local draft only.
