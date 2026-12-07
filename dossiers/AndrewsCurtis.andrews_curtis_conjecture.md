# The Andrews-Curtis conjecture.

**Left to Solve ID** `AndrewsCurtis.andrews_curtis_conjecture`

Reduce normally generating free-group relator tuples using Andrews–Curtis moves. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/AndrewsCurtis.lean#L77) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/AndrewsCurtis.andrews_curtis_conjecture)

## Reduction and accepted work

The selected conditional route is [R1](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/reductions/AndrewsCurtis.andrews_curtis_conjecture.R1.lean). Each reduction derives its parent only after all of its inputs are proved; the route is not an unconditional proof.

No accepted sibling proof on this selected route was found in the pinned problem record and upstream proof snapshot. The reductions themselves supply conditional implications.

## Remaining Lean goal

- **`AndrewsCurtis.andrews_curtis_conjecture.R1.H1`**: [declaration 801114](https://wiki.lefttosolve.com/api/decl/801114). After erasing the first generator, the remaining relators can be made
to normally generate the smaller free group.

```lean
∀ n : ℕ, 2 ≤ n → ∀ r : RelatorTuple (n + 1), NormallyGenerates r → ∃ s, Equivalent r s ∧ NormallyGenerates (fun j : Fin n => FreeGroup.lift (Fin.cons 1 FreeGroup.of) (s j.succ))
```

- **`AndrewsCurtis.andrews_curtis_conjecture.R1.H2`**: [declaration 801115](https://wiki.lefttosolve.com/api/decl/801115). Suppose erasing the first generator already gives the tuple
`(1, x₁, …, xₙ)`. Find a representative whose first relator equals
the first generator in the group presented by the other relators.

```lean
∀ n : ℕ, 0 < n → ∀ r : RelatorTuple (n + 1), NormallyGenerates r → (∀ i, FreeGroup.lift (Fin.cons 1 FreeGroup.of : Fin (n + 1) → FreeGroup (Fin n)) (r i) = (Fin.cons 1 FreeGroup.of : Fin (n + 1) → FreeGroup (Fin n)) i) → ∃ s, Equivalent r s ∧ (s 0)⁻¹ * FreeGroup.of 0 ∈ Subgroup.normalClosure (Set.range (fun j : Fin n => s j.succ))
```

## Proof lead

For H1 seek a move sequence whose projection after deleting the first generator still normally generates the smaller free group. For H2 prove that a tuple with prescribed projected relators can be moved so its first relator differs from the first generator by the normal closure of the others. These are substantive move-construction lemmas, not consequences of normal generation alone. This is an unverified research lead. No new computation or Lean check was run for this dossier.

## Verification

Checked 2026-12-07 against wiki index `b5e5328b95fd573da1ae6e0464c7d6c0395b071f`. The problem record remains open and the wiki dossier endpoint reported no dossier. Upstream `main` snapshot `1e99b5a3aec37484f26b0f846707cc3bc7f14151` was checked for these exact absent proof paths: `proofs/AndrewsCurtis.andrews_curtis_conjecture.lean`, `proofs/AndrewsCurtis.andrews_curtis_conjecture.R1.H1.lean`, `proofs/AndrewsCurtis.andrews_curtis_conjecture.R1.H2.lean`. Accepted links above were checked against that proof-tree snapshot. The pinned declaration records supply goal evidence where full Lean source was not downloaded. Pending submissions and desk availability were not checked. [Frontier](https://wiki.lefttosolve.com/api/frontier/AndrewsCurtis.andrews_curtis_conjecture)
