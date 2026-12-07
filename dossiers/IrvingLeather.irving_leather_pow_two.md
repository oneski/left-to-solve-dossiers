# The Irving–Leather conjecture on stable matchings — irving leather pow two

**Left to Solve ID** `IrvingLeather.irving_leather_pow_two`

Thurber's §2 attributes to Irving and Leather the conjecture that their construction attains
the maximum number of stable matchings at every power-of-two size.

[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/statements/IrvingLeather.irving_leather_pow_two.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/IrvingLeather.irving_leather_pow_two) · [Indexed root declaration](https://wiki.lefttosolve.com/api/problem/IrvingLeather.irving_leather_pow_two)

## Reduction and accepted work

The selected frontier dependency tree uses [`IrvingLeather.irving_leather_pow_two.R2`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/IrvingLeather.irving_leather_pow_two.R2.lean). These reductions are conditional implications; the remaining leaf below is required to close this route.

- [Accepted `IrvingLeather.irving_leather_pow_two.R2.H1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/IrvingLeather.irving_leather_pow_two.R2.H1.lean): discharges the sibling branch `IrvingLeather.irving_leather_pow_two.R2.H1`. Indexed conclusion: `Prop := ∀ k, irvingLeatherCount k ≤ maxStableMatchings (2 ^ k)`.

## Remaining Lean goal

Open leaf **`IrvingLeather.irving_leather_pow_two.R2.H2`**, declaration `OMA.R_IrvingLeather_irving_leather_pow_two_R2.H2`: [pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/IrvingLeather.irving_leather_pow_two.R2.lean#L580-L587) · [full declaration record](https://wiki.lefttosolve.com/api/decl/931437).

```lean
Prop := ∀ (k : ℕ) (s : Finset (Matching (2 ^ k))) (r : Fin (2 ^ k) → Equiv.Perm (Fin (2 ^ k))), s.card = irvingLeatherCount k + 1 → (∀ i j, i ≤ j → ∃ a ∈ s, a i = j) → (∀ i j, i ≠ j → r i j < r i i) → (∀ t ⊆ s, ∀ z : Fin (2 ^ k) → ℕ, t.card ^ 2 * (∏ w, z w) ≤ ∏ i, ∑ w ∈ t.image (fun a => a i), z w) → ∃ w, ¬ WellFounded (fun j m => ∃ a ∈ s, a j = w ∧ r m w < r m (a m))
```

## Proof lead

**Proposed, unverified.** Convert the product inequality on subfamilies into a counting obstruction for well-founded preference relations. Prove the contrapositive by choosing ranks along every presumed well-founded relation and substituting these ranks as z. No proof or computation was run for this dossier.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80` (built 2026-12-07T18:41:45.201Z). Existing local and wiki dossiers were checked; the wiki returned no dossier. Frontier evidence is the supplied `batch-12.json`; full context is the downloaded problem record. Reduction and proof links are pinned to the wiki revision.

Upstream `main` snapshot `ebe92f25d4dfa0bcc7c365c3b9db0f980e670b95`: exact paths `proofs/IrvingLeather.irving_leather_pow_two.lean`, `proofs/IrvingLeather.irving_leather_pow_two.R2.H2.lean` were absent from the supplied proofs-tree inventory. This is a path-presence check, not a fresh build or a check of pending submissions. Full Lean sources were not downloaded; the pinned declaration records are the statement evidence. Desk availability and pending submissions were not checked. No claim or submission was made.
