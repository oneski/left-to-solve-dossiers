# Floating-body homothety conjecture for centrally symmetric convex bodies

**Left to Solve ID** `floating-body-homothety-conjecture`

The Schütt–Werner homothety conjecture, in the centrally symmetric case recorded here, says that if a centrally symmetric convex body is homothetic to one of its convex floating bodies, then the body is an ellipsoid. The indexed Lean statement is that implication.

[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/56f3b467a3c468df2d9c1f69d6dcf86b0e76255c/statements/floating-body-homothety-conjecture.lean#L62-L70) · [Wiki problem](https://wiki.lefttosolve.com/problem/floating-body-homothety-conjecture)

## Reduction and accepted work

The wiki index lists only the statement file. There is no reduction file and no accepted proof. Progress is open 1, solved 0, closed false. The frontier cheapest path is the root itself: `via=[]`, `openNeeded=1`. The catalogue title is absent; the statement file title is the module heading.

The root is `OMA.S_floating_body_homothety_conjecture.main` [#3218239], indexed `open`. A convex body is a compact convex set with nonempty interior in `EuclideanSpace ℝ (Fin n)`. Central symmetry is symmetry about some centre `c`. The convex floating body `floatingBody K t` is the intersection of all closed half-spaces whose complementary side cuts from `K` a set of volume at most `t` [#3218238]. The hypothesis asks for some `t` with `0 < t < volume K / 2` such that `floatingBody K t` is a translate of a positive multiple of `K`. The conclusion is that `K` is the image of the closed Euclidean unit ball under an affine map.

The module documentation records that every ellipsoid is homothetic to each of its floating bodies in this range, that a recent paper proves the conjecture for centrally symmetric bodies of revolution in dimension at least 3 and for centrally symmetric planar bodies with a reflection axis, and that the general centrally symmetric case remains open. The non-symmetric conjecture and those proved special cases are not part of the Lean statement.

## Remaining Lean goal

Open leaf **`floating-body-homothety-conjecture`**: `OMA.S_floating_body_homothety_conjecture.main` [#3218239], indexed `open`.

```lean
∀ (n : ℕ) (K : Set (EuclideanSpace ℝ (Fin n))), Convex ℝ K → IsCompact K → (interior K).Nonempty → (∃ c : EuclideanSpace ℝ (Fin n), ∀ y ∈ K, (2 : ℝ) • c - y ∈ K) → (∃ t : ENNReal, 0 < t ∧ t < volume K / 2 ∧ ∃ lam : ℝ, 0 < lam ∧ ∃ x : EuclideanSpace ℝ (Fin n), floatingBody K t = (fun y => x + lam • y) '' K) → ∃ f : EuclideanSpace ℝ (Fin n) →ᵃ[ℝ] EuclideanSpace ℝ (Fin n), K = f '' Metric.closedBall 0 1
```

The leaf is the root. No reuse proof is marked ready.

## Proof lead

The cases `n ≤ 1` are elementary: a centrally symmetric convex body is then a point or a segment, and a segment is an affine image of the unit ball. A first Lean step is to discharge those dimensions and reduce to `n ≥ 2` with the centre at the origin.

The published special cases in the module documentation are the next formal targets: centrally symmetric bodies of revolution in dimension at least 3, and centrally symmetric planar bodies with a reflection axis. The Lean bridge is the translation of those symmetry hypotheses into the floating-body definition [#3218238] and of the ellipsoid conclusion into an affine image of `closedBall 0 1`.

For the general centrally symmetric case, a concrete invariant is the support function of `K_t` compared with a scaled support function of `K`. Homothety forces a constant ratio of those support functions; the remaining step is to deduce that the support function of `K` is that of an ellipsoid. This lead is unverified; no Lean proof was performed.

## Verification

Checked 2026-12-23. Wiki index commit `f7239b762482fd2a64e09494420a69cd03eea23d`, index build `2026-12-24T02:52:21.687Z`. `GET /api/brief/floating-body-homothety-conjecture`, `GET /api/problem/floating-body-homothety-conjecture`, and `GET /api/frontier/floating-body-homothety-conjecture` returned HTTP 200. The brief and problem records have null catalogue title, statement, and Lean text; the reading above uses the pinned module documentation of [#3218238] and [#3218239]. `GET /api/dossier/floating-body-homothety-conjecture` returned HTTP 404. The floating-body definition was read from `GET /api/decl/3218238`. Declaration URLs returned by the index are pinned at `56f3b467a3c468df2d9c1f69d6dcf86b0e76255c`. Full upstream `main` was not checked by an independent GitHub tree listing. The wiki failure index reported `failures: 0` at `/api/info`. No Lean compilation and no `oma.sh check` were performed. Desk availability and pending wiki submissions were not claimed. This file is a local draft only.
