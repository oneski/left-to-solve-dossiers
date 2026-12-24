# Primes below p whose product is 1 modulo p

**Left to Solve ID** `every-prime-p-29-has-two-primes-below-p-whose-product-is-1-m-p-0071`

For a prime `p`, let `R(p)` count ordered pairs of primes `q₁, q₂ < p` with `q₁ q₂ ≡ 1 (mod p)`. The conjecture is that `R(p) ≥ 1` for every prime `p > 29`. Equivalently, some prime `q < p` has a modular inverse that is also prime.
[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/3d785b59e5a4c47d7367f0f2351f300bf340549e/statements/every-prime-p-29-has-two-primes-below-p-whose-product-is-1-m-p-0071.lean#L48-L49) · [Wiki problem](https://wiki.lefttosolve.com/problem/every-prime-p-29-has-two-primes-below-p-whose-product-is-1-m-p-0071)

Source: https://lefttosolve.com/p/every-prime-p-29-has-two-primes-below-p-whose-product-is-1-m-p-0071

## Reduction and accepted work

The wiki file list contains only the statement file. There is no reduction file and no accepted proof. Progress is open 1, solved 0, closed false. The cheapest frontier has `via=[]`, `openNeeded=1`, `ready=0`.

The root `OMA.S_every_prime_p_29_has_two_primes_below_p_whose_product_is_1_m_p_0071.main` [#3208051] is open. No reuse candidate is listed.

The module documentation records the proposer's examples, including `R(31) ≥ 1` from `(11, 17)`, and a reported computation that `R(p) = 0` for `p ≤ 20000` only at `2, 11, 29`. That computation was not Lean-checked here. The asymptotic `R(p) ∼ p / (ln p)²` is explicitly not part of the indexed question.

## Remaining Lean goal

The only open leaf is the root node, declaration [#3208051].

```lean
∀ p : ℕ, p.Prime → 29 < p → 1 ≤ R p
```

`R p` counts ordered pairs in `Nat.primesBelow p ×ˢ Nat.primesBelow p`, so `(q, q)` is allowed when `q² ≡ 1 (mod p)`.

## Proof lead

A first Lean step is to unfold `R` and prove the claim for a finite initial range of primes past 29 by explicit inverse pairs, matching the documented examples. For the infinite tail, a modular-hyperbola estimate strong enough to force `R(p) ≥ 1` would be needed; Shparlinski's survey cited in the statement discusses products of primes on modular hyperbolas but does not state this conjecture. Any such estimate would still need a Lean bridge to `1 ≤ R p`.

The finite computation through 20000 is unverified in Lean. No reuse proof was available.

## Verification

Checked 2026-12-23. Wiki index commit `f7239b762482fd2a64e09494420a69cd03eea23d` from `/api/info`. Full upstream `main` trees were not fetched. Evidence used: `/api/brief`, `/api/problem`, `/api/frontier`, `/api/decl/3208051`, and the wiki file list containing only the statement file. Declaration URLs point at commit `3d785b59e5a4c47d7367f0f2351f300bf340549e`. Root proof path is absent. `GET /api/dossier/...` returned HTTP 404. No Lean compilation and no `oma.sh check` were performed. This file is a local draft only.
