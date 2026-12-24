# Central second derivative of elliptic curve 234446.a1

**Left to Solve ID** `bsd-234446-second-derivative`

Let `E/ℚ` be the elliptic curve `y² + xy = x³ − x² − 79x + 289`, LMFDB label 234446.a1, of conductor `234446 = 2 · 117223`. The problem is to prove that the second derivative of the completed L-function vanishes at the centre: `L''(E, 1) = 0`.

[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/f7239b762482fd2a64e09494420a69cd03eea23d/statements/bsd-234446-second-derivative.lean#L55-L59) · [Wiki problem](https://wiki.lefttosolve.com/problem/bsd-234446-second-derivative)

## Reduction and accepted work

The wiki index lists only `statements/bsd-234446-second-derivative.lean`. There is no reduction file and no accepted proof. Progress is open 1, solved 0, closed false.

The module documentation writes the Euler product in the arithmetic normalization for `Re s > 3/2`, with local factors `(1 + 2^(−s))^(−1)` and `(1 − 117223^(−s))^(−1)` at the two bad primes, and the usual quadratic factor at every other prime. The Lean statement packages those factors as `localFactor` and asks for an entire `L` that equals the product on `Re s > 3/2` and satisfies `iteratedDeriv 2 L 1 = 0`. Existence of the continuation is part of the claim; the documentation notes that modularity supplies it, but modularity is not an indexed hypothesis here.

The frontier cheapest path is `via=[]` with `openNeeded=1`, `ready=0`, `reduced=False`, `settled=False`. The single open leaf is the root.

## Remaining Lean goal

The only open leaf is node `bsd-234446-second-derivative`, declaration `OMA.S_bsd_234446_second_derivative.main` [#3007975], status `open`.

```lean
∃ L : ℂ → ℂ, Differentiable ℂ L ∧ (∀ s : ℂ, 3 / 2 < s.re → HasProd (fun p : Nat.Primes => localFactor p s) (L s)) ∧ iteratedDeriv 2 L 1 = 0
```

`HasProd` is unconditional convergence of the Euler product. The identity theorem makes the entire continuation unique if it exists. No reuse candidate is marked ready.

## Proof lead

A concrete next step is to identify the modular form of weight 2 and level 234446 attached to this curve, prove the functional equation with root number `−1` or with a forced even vanishing order at least 3, and then transfer `L''(E, 1) = 0` to the entire continuation. The Lean bridge that remains is: Mathlib’s `WeierstrassCurve.LSeries` or a direct Euler-product continuation, identification of `localFactor` with the standard local polynomials of this model, and a theorem that the analytic rank is at least 3 if the second derivative vanishes and the first derivative also vanishes.

A computational lead is to certify the first three Taylor coefficients at `s = 1` from a modular-symbol or Dokchitser evaluation, then formalize the evaluation. This draft did not run such a computation, and no numerical range was Lean-checked.

Both routes are unverified. The statement asks only for vanishing of the second derivative, not for the full Birch–Swinnerton-Dyer formula.

## Verification

Checked 2026-12-23. Wiki index commit `f7239b762482fd2a64e09494420a69cd03eea23d`, index build `2026-12-24T02:52:21.687Z`. Evidence used: brief, problem, frontier, dossier HTTP 404, failures HTTP 200 with 0 reports, and `GET /api/decl/3007975`. Indexed files: `statements/bsd-234446-second-derivative.lean` only. Full upstream `main` sources were not downloaded; the pinned wiki declaration and module documentation were used. No Lean compilation and no `oma.sh check` were performed. This file is a local draft only.
