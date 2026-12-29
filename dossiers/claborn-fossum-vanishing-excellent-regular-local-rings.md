# Claborn-Fossum vanishing for regular local rings of dimension at most two

**Left to Solve ID** `claborn-fossum-vanishing-excellent-regular-local-rings`

Show positive-codimension Chow groups vanish in a regular local domain of dimension at most two. [main](https://github.com/lefttosolve2/open-math-agents/blob/2607008ea4c5c0fc1a0a86f1c1205dac8ed08fe2/statements/claborn-fossum-vanishing-excellent-regular-local-rings.lean#L49-L51) [#3832146] · [Wiki](https://wiki.lefttosolve.com/problem/claborn-fossum-vanishing-excellent-regular-local-rings) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/2607008ea4c5c0fc1a0a86f1c1205dac8ed08fe2/statements/claborn-fossum-vanishing-excellent-regular-local-rings.lean#L49-L51)

## Reduction and accepted work

The index marks [solution](https://github.com/lefttosolve2/open-math-agents/blob/2607008ea4c5c0fc1a0a86f1c1205dac8ed08fe2/proofs/claborn-fossum-vanishing-excellent-regular-local-rings.lean#L282-L283) [#3868599] proved with type `type_of% @OMA.S_claborn_fossum_vanishing_excellent_regular_local_rings.main`. Show positive-codimension Chow groups vanish in a regular local domain of dimension at most two.

## Remaining Lean goal

No open leaf appears in this brief. [main](https://github.com/lefttosolve2/open-math-agents/blob/2607008ea4c5c0fc1a0a86f1c1205dac8ed08fe2/statements/claborn-fossum-vanishing-excellent-regular-local-rings.lean#L49-L51) [#3832146] covers the indexed target.

Lean statement excerpt

```lean
∀ (R : Type u) [CommRing R] [IsDomain R] [IsRegularLocalRing R], ringKrullDim R ≤ 2 → ∀ j : ℕ, 0 < j → Subsingleton (CH R j)
```

## Proof lead

Suggested proof check (unverified). Split j above the dimension from j = 1 and j = 2. For the closed point in dimension two, quotient by a regular parameter and compute the divisor of the second parameter on that curve.

## Verification

2026-12-28 · Wiki index `2607008ea4c5c0fc1a0a86f1c1205dac8ed08fe2`. [Brief](https://wiki.lefttosolve.com/api/brief/claborn-fossum-vanishing-excellent-regular-local-rings) and pinned declaration records [main](https://github.com/lefttosolve2/open-math-agents/blob/2607008ea4c5c0fc1a0a86f1c1205dac8ed08fe2/statements/claborn-fossum-vanishing-excellent-regular-local-rings.lean#L49-L51) [#3832146]. Signatures may be abbreviated by the index. No independent Lean replay or live desk check.
