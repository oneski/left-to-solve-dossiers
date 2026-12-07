# Support classification in a relative derived category

**Left to Solve ID** `arxiv-2611.04690`

Over a commutative noetherian ring, bounded-below finite-cohomology objects supported in a specialization-closed set should be exactly the objects in the specified generated subcategory. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/statements/arxiv-2611.04690.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2611.04690)

## Reduction and accepted work

The wiki record contains only `statements/arxiv-2611.04690.lean`: no indexed reduction or accepted proof contributes an intermediate result. The root itself remains open.

## Remaining Lean goal

- `arxiv-2611.04690` · [exact Lean declaration](https://wiki.lefttosolve.com/api/decl/1037108).

```lean
∀ (R : Type u) [CommRing R] [IsNoetherianRing R] (W : Set (PrimeSpectrum R)), (∀ p q : PrimeSpectrum R, p ∈ W → p.asIdeal ≤ q.asIdeal → q ∈ W) → ∀ X : Derived R, (IsBelowFinite X ∧ IsSupported W X) ↔ InGeneratedSubcategory W X
```

Definition context: [`OMA.S_arxiv_2611_04690.instance_L11`](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/statements/arxiv-2611.04690.lean#L11-L12); [`OMA.S_arxiv_2611_04690.Derived`](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/statements/arxiv-2611.04690.lean#L14-L14); [`OMA.S_arxiv_2611_04690.cohomology`](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/statements/arxiv-2611.04690.lean#L16-L17); [`OMA.S_arxiv_2611_04690.IsBelowFinite`](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/statements/arxiv-2611.04690.lean#L19-L20); [`OMA.S_arxiv_2611_04690.IsSupported`](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/statements/arxiv-2611.04690.lean#L22-L23); [`OMA.S_arxiv_2611_04690.IsBoundedSupported`](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/statements/arxiv-2611.04690.lean#L25-L27); [`OMA.S_arxiv_2611_04690.IsAdmissible`](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/statements/arxiv-2611.04690.lean#L30-L32): The admissibility criterion for coproducts in the bounded-below finite-cohomology category.; [`OMA.S_arxiv_2611_04690.RelativelyLocalizing`](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/statements/arxiv-2611.04690.lean#L34-L40); [`OMA.S_arxiv_2611_04690.InGeneratedSubcategory`](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/statements/arxiv-2611.04690.lean#L43-L46): Membership in the smallest relatively localizing thick subcategory containing the generators..

## Proof lead

For the forward direction, approximate the object by truncations and build each finite cohomology module from generators with support in W. For the reverse, prove the support and finiteness conditions are preserved by the exact operations allowed in `RelativelyLocalizing`, especially its admissible coproducts. The ordinary unrestricted localizing-category theorem may not match this relative admissibility condition. This is an unverified research lead; no numerical range or Lean proof was checked, and no reuse proof is asserted.

## Verification

Checked 2026-12-07 against wiki index `11f4e7370d10c88084285a0edf6fa6345e013807`. The wiki dossier endpoint reported no existing dossier and the problem endpoint reported an open root. In the complete pinned upstream `main` proof tree at `480c335ac5c68105c151e2b5664104e475baa8d5`, the exact root and leaf path `proofs/arxiv-2611.04690.lean` is absent (root and leaf coincide). Statement and definition details above use indexed declaration records; full source bodies were not independently checked. Pending submissions and desk availability were not checked.
