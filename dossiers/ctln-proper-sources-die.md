# Does a model neuron that no other neuron excites always fall silent?

**Left to Solve ID** `ctln-proper-sources-die`

Show that every proper source in the specified threshold network decays to zero from nonnegative initial data. [Wiki](https://wiki.lefttosolve.com/problem/ctln-proper-sources-die) · [Lean root record](https://github.com/lefttosolve2/open-math-agents/blob/df73b7cde6c2fee80b690c672b847dfd7dc5db4b/statements/ctln-proper-sources-die.lean#L41-L48) [#3976323]

## Reduction and accepted work

The direct proof [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/df73b7cde6c2fee80b690c672b847dfd7dc5db4b/proofs/ctln-proper-sources-die.lean#L460-L463) [#4009647] has indexed type `type_of% @OMA.S_ctln_proper_sources_die.main`. A local step to inspect is [`CTLNProperProof.ctln_proper_source_dies_adapted`](https://github.com/lefttosolve2/open-math-agents/blob/df73b7cde6c2fee80b690c672b847dfd7dc5db4b/proofs/ctln-proper-sources-die.lean#L425-L456) [#4009646] with signature `{n : Nat} (G : Fin n -> Fin n -> Prop) [DecidableRel G] (eps delta theta : Real) (hdelta : 0 < delta) (htheta : 0 < theta) (heps : 0 < eps) (hepsdelta : eps < delta / (delta + 1)) (s : Fin n) (hsrc : ProperSource G s) (x : Real -> Fin n -> Real) (hx0 : forall k, 0 <= x 0 k) (hx :…`.

## Remaining Lean goal

No open leaves remain in the indexed frontier. Indexed statement or extract [#3976323] 

```lean
∀ {n : ℕ} (G : Fin n → Fin n → Prop) [DecidableRel G] (ε δ θ : ℝ), 0 < δ → 0 < ε → ε < δ / (δ + 1) → 0 < θ → ∀ (s : Fin n), ProperSource G s → ∀ (x : ℝ → Fin n → ℝ), (∀ i, 0 ≤ x 0 i) → (∀ t : ℝ, 0 ≤ t → HasDerivWithinAt x (field G ε δ θ (x t)) (Set.Ici 0) t) → Tendsto (fun t => x t s) atTop (𝓝 0)
```

## Proof lead

Independent verification idea (unverified) — First prove coordinate nonnegativity by differentiating exp(t)xᵢ. Compare the source with an outgoing neighbor using the strict parameter gap, tracking separately the intervals where the neighbor input is clipped to zero.

## Verification

2026-12-28 · Wiki index `df73b7cde6c2fee80b690c672b847dfd7dc5db4b`. Checked the brief and frontier against pinned declaration records only. No source replay or Lean compilation.
