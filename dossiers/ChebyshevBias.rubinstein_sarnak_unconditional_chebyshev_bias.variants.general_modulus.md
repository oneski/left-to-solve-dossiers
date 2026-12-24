# General-modulus Chebyshev bias: existence, bias and non-degeneracy

**Left to Solve ID** `ChebyshevBias.rubinstein_sarnak_unconditional_chebyshev_bias.variants.general_modulus`

Fix `q ≥ 3`, a quadratic residue `a` and a non-residue `b`, both coprime to `q`. The target asks for a logarithmic density `δ` of the set where `π(n; q, a) < π(n; q, b)`, with `1/2 < δ < 1`. The reduction splits that claim into existence of the logarithmic density, a lower bound strictly above `1/2`, and positive lower logarithmic density of the complementary set.

[Wiki problem](https://wiki.lefttosolve.com/problem/ChebyshevBias.rubinstein_sarnak_unconditional_chebyshev_bias.variants.general_modulus) · [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/3d785b59e5a4c47d7367f0f2351f300bf340549e/reductions/ChebyshevBias.rubinstein_sarnak_unconditional_chebyshev_bias.variants.general_modulus.R2.lean#L33-L36) · [Wiki declaration](https://wiki.lefttosolve.com/api/decl/2935251)

## Reduction and accepted work

The wiki index lists only `reductions/ChebyshevBias.rubinstein_sarnak_unconditional_chebyshev_bias.variants.general_modulus.R2.lean`. There is no statement file and no root proof. Frontier: `openNeeded=3`, `reduced=True`, `via=['….R2']`, `settled=False`.

`OMA.R_….R2.main` [#2935256] is proved with signature `H1 → H2 → H3 → main`. The module documentation says `H2` gives `δ ≥ c > 1/2` and `H3` gives `δ ≤ 1 − c < 1`. Two elementary lemmas on the reduction file compare logarithmic averages [#2935255] and bound the harmonic sum [#2935254].

## Remaining Lean goal

Three open leaves remain.

**`….R2.H1`** [#2935251]:

```lean
∀ q a b : ℕ, 3 ≤ q → a.Coprime q → b.Coprime q → IsSquare (a : ZMod q) → ¬ IsSquare (b : ZMod q) → ∃ δ : ℝ, Set.HasLogDensity {n : ℕ | n.primeCountingMod q a < n.primeCountingMod q b} δ
```

**`….R2.H2`** [#2935252] asks for `c > 1/2` such that the logarithmic average of the same set is eventually at least `c`.

**`….R2.H3`** [#2935253] asks for `c > 0` such that the complementary set, where `b` does not lead, has logarithmic average eventually at least `c`.

All three leaves are `ready=false`. The module documentation says all three remain open unconditionally.

## Proof lead

Address `H1` first: existence of the logarithmic density. Under GRH and a linear-independence hypothesis on zeros of Dirichlet `L`-functions, Rubinstein–Sarnak identify the race with a limiting distribution of an almost-periodic function of `log log x`, which yields a logarithmic density. An unconditional Lean proof of `H1` would need either that analytic input or a different existence argument. `H2` is the actual bias `δ > 1/2` and is the historically observed Chebyshev phenomenon; `H3` says the residue class still leads on a positive-density set of scales. After all three leaves are proved, `R2` assembles the root. This lead is conditional on those analytic hypotheses and was not Lean-checked.

## Verification

Checked 2026-12-23 against wiki index `f7239b762482fd2a64e09494420a69cd03eea23d` (built `2026-12-24T02:52:21.687Z`). Upstream commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. No statement file is present. Brief title, statement, and lean were empty; the reduction module documentation and frontier leaves were used. Declaration URLs pointed at blob `3d785b59e5a4c47d7367f0f2351f300bf340549e`. `GET /api/dossier/ChebyshevBias.rubinstein_sarnak_unconditional_chebyshev_bias.variants.general_modulus` returned HTTP 404. Failure reports: 0. No Lean compilation and no `oma.sh check`. This file is a local draft only.
