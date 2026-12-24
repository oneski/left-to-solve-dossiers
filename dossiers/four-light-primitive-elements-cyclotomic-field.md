# Primitive elements with four terms in 𝔽₂[x]/(1 + x + ⋯ + x^(p−1))

**Left to Solve ID** `four-light-primitive-elements-cyclotomic-field`

Let `p > 5` be prime and assume 2 is a primitive root modulo `p`, so `K_p = 𝔽₂[x]/(Φ_p)` is a field. The question is whether some four-term sum `∑_{a ∈ S} x^a` generates the multiplicative group of `K_p`.

[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/3d785b59e5a4c47d7367f0f2351f300bf340549e/statements/four-light-primitive-elements-cyclotomic-field.lean#L52-L58) · [Wiki problem](https://wiki.lefttosolve.com/problem/four-light-primitive-elements-cyclotomic-field) · [Wiki declaration](https://wiki.lefttosolve.com/api/decl/3231714)

## Reduction and accepted work

Indexed files: only the statement. No reduction and no accepted proof. Frontier: `openNeeded=1`, `ready=0`, `reduced=False`. The module documentation gives both the lights-around-a-circle reading and the cyclotomic reading, and states that `main` is the affirmative answer.

`OMA.S_four_light_primitive_elements_cyclotomic_field.main` [#3231714] is open.

## Remaining Lean goal

The only open leaf is the root:

```lean
∀ p : ℕ, p.Prime → 5 < p → orderOf (2 : ZMod p) = p - 1 → ∃ S : Finset ℕ, S ⊆ Finset.range p ∧ S.card = 4 ∧ ∀ y : AdjoinRoot (Polynomial.cyclotomic p (ZMod 2)), y ≠ 0 → ∃ n : ℕ, 0 < n ∧ (∑ a ∈ S, AdjoinRoot.root (Polynomial.cyclotomic p (ZMod 2)) ^ a) ^ n = y
```

The generator condition is that every nonzero field element is a positive power of the four-term sum. The leaf is `ready=false`.

## Proof lead

The hypothesis `orderOf (2 : ZMod p) = p − 1` is exactly irreducibility of `Φ_p` over `𝔽₂`. A first computational check is to enumerate 4-subsets for small such primes, for example `p = 11` if it satisfies the primitive-root condition, and test multiplicative order of each four-term sum in `𝔽_{2^{p−1}}`. For the universal statement, one needs either a construction of a four-term primitive element or a prime counter-example. Known results on primitive elements with few nonzero coefficients in finite fields of characteristic 2 are the natural literature to adapt; any imported theorem must match the cyclotomic model `AdjoinRoot (cyclotomic p (ZMod 2))` rather than an arbitrary presentation of `𝔽_{2^{p−1}}`. This lead is unverified.

## Verification

Checked 2026-12-23 against wiki index `f7239b762482fd2a64e09494420a69cd03eea23d` (built `2026-12-24T02:52:21.687Z`). Upstream commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. Brief lean/statement were empty; `/api/decl/3231714` supplied the module documentation. Declaration URL pointed at blob `3d785b59e5a4c47d7367f0f2351f300bf340549e`. Indexed files: `statements/four-light-primitive-elements-cyclotomic-field.lean`. `GET /api/dossier/four-light-primitive-elements-cyclotomic-field` returned HTTP 404. Failure reports: 0. No Lean compilation and no `oma.sh check`. This file is a local draft only.
