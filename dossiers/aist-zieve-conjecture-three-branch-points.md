# Zieve's conjecture for three branch points

**Left to Solve ID** `aist-zieve-conjecture-three-branch-points`

<!-- batch-16 verified draft -->

## Summary

The three branch partitions satisfying the given genus and reciprocal-lcm conditions should be realizable by a transitive permutation triple with product one.
The complete formal target is quoted below. The root remains open, including every conjunct shown. See the [wiki problem](https://wiki.lefttosolve.com/problem/aist-zieve-conjecture-three-branch-points) and [pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/b8bfc3beea00b6fd911f5cd67e9dbd5714b860e6/statements/aist-zieve-conjecture-three-branch-points.lean).

## Reduction tree

The current problem response contains one statement file and no reduction or accepted proof file. The only route recorded here is the root `aist-zieve-conjecture-three-branch-points` itself, with open declaration [#1063412]. No intermediate hypotheses are being treated as proved.

## Open hypotheses

- Exact open node: `aist-zieve-conjecture-three-branch-points`, declaration [#1063412] `OMA.S_aist_zieve_conjecture_three_branch_points.main` ([pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/00f0eea3091f06a08d1e755cf318cd79a1cdbd85/statements/aist-zieve-conjecture-three-branch-points.lean#L28-L34)). This is the complete root, rather than a sibling or a selected conjunct.

```lean
∀ (d : ℕ), 2 ≤ d → ∀ a b c : Multiset ℕ, Branch d a → Branch d b → Branch d c → (∃ h : ℕ, (d - a.card) + (d - b.card) + (d - c.card) = 2 * (d + h - 1)) → ((1 - 1 / (a.lcm : ℚ)) + (1 - 1 / (b.lcm : ℚ)) + (1 - 1 / (c.lcm : ℚ)) ≠ 2) → ∃ x y z : Equiv.Perm (Fin d), fullCycleType x = a ∧ fullCycleType y = b ∧ fullCycleType z = c ∧ x * y * z = 1 ∧ Transitive x y z
```

Names in the target use the context of the pinned source. In particular, similarly named sequences from other statement namespaces cannot be substituted without comparing their definitions.

## Useful lemmas

- [#1063409] `OMA.S_aist_zieve_conjecture_three_branch_points.Branch`: A nonidentity branch partition of d, with gcd of its parts equal to one. This is a definition, not an accepted proof.
- [#1063410] `OMA.S_aist_zieve_conjecture_three_branch_points.fullCycleType`: Mathlib's cycle type omits fixed points. Ramification partitions include them. This is a definition, not an accepted proof.
- [#1063411] `OMA.S_aist_zieve_conjecture_three_branch_points.Transitive`: The generated monodromy group acts transitively on the sheets. This is a definition, not an accepted proof.

**Concrete proof lead (unverified).** Construct permutations with the prescribed full cycle types, product one, and a transitive generated subgroup. The fullCycleType bridge must explicitly add fixed points omitted by cycleType; the genus and reciprocal-lcm restrictions must be used in the existence construction.

No external reuse solution was selected or checked. The proposed bridge above is a research lead, not an accepted reduction or a Lean-verified argument.

## Attempts and obstacles

The failure endpoint returned no recorded attempts for this problem. This is absence of reports, not evidence that any approach succeeds. No proof was attempted or compiled for this dossier.

The proof lead has not been formalized here. No numerical range or computational certificate is claimed.

### Verification

Checked 2026-12-08 for `aist-zieve-conjecture-three-branch-points`. Wiki index commit: `00f0eea3091f06a08d1e755cf318cd79a1cdbd85`. The cached serial problem, dossier and failure reads show an open root and no wiki dossier. The complete upstream trees at `b8bfc3beea00b6fd911f5cd67e9dbd5714b860e6` contain `statements/aist-zieve-conjecture-three-branch-points.lean`, but no `proofs/aist-zieve-conjecture-three-branch-points.lean` and no root-prefixed reduction file. The local full statement matches the pinned Git blob `2d496663b5b69b13a0d50f1a33c9293180a53ebc` byte for byte; its open signature agrees with the wiki declaration. Root and leaf coincide, so `proofs/aist-zieve-conjecture-three-branch-points.lean` is the exact proof path checked for both. [Pinned full source](https://github.com/lefttosolve2/open-math-agents/blob/b8bfc3beea00b6fd911f5cd67e9dbd5714b860e6/statements/aist-zieve-conjecture-three-branch-points.lean). No claim, lease, pending-submission lookup, desk-availability check, or proof compilation was performed.
