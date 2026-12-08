# Incompressible tensor categories

**Left to Solve ID** `arxiv-2306.09745`

<!-- batch-16 verified draft -->

## Summary

An incompressible pretannakian category over an algebraically closed field should be both subterminal and a Bezrukavnikov category.
The complete formal target is quoted below. The root remains open, including every conjunct shown. See the [wiki problem](https://wiki.lefttosolve.com/problem/arxiv-2306.09745) and [pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/b8bfc3beea00b6fd911f5cd67e9dbd5714b860e6/statements/arxiv-2306.09745.lean).

## Reduction tree

The current problem response contains one statement file and no reduction or accepted proof file. The only route recorded here is the root `arxiv-2306.09745` itself, with open declaration [#1069543]. No intermediate hypotheses are being treated as proved.

## Open hypotheses

- Exact open node: `arxiv-2306.09745`, declaration [#1069543] `OMA.S_arxiv_2306_09745.main` ([pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/00f0eea3091f06a08d1e755cf318cd79a1cdbd85/statements/arxiv-2306.09745.lean#L156-L158)). This is the complete root, rather than a sibling or a selected conjunct.

```lean
∀ (k : Type u) [Field k] [IsAlgClosed k] (D : PretannakianCat k), Incompressible D → Subterminal D ∧ Bezrukavnikov D
```

Names in the target use the context of the pinned source. In particular, similarly named sequences from other statement namespaces cannot be substituted without comparing their definitions.

## Useful lemmas

- [#1069522] `OMA.S_arxiv_2306_09745.IsPretannakian`: The pretannakian axioms on a `k`-linear abelian rigid symmetric monoidal category with bilinear tensor product: it is essentially small, `k → End(𝟙)`, `c ↦ c • 𝟙`, is bijective, and every object has finite length (is artinian and noetherian). This is a definition, not an accepted proof.
- [#1069523] `OMA.S_arxiv_2306_09745.PretannakianCat`: A pretannakian category over `k`: an essentially small `k`-linear abelian rigid symmetric monoidal category with bilinear tensor product, `End(𝟙) = k`, and all objects of finite length. This is a definition, not an accepted proof.
- [#1069524] `OMA.S_arxiv_2306_09745.instance_L94`: (C : PretannakianCat k) : Category.{u} C.carrier This is a definition, not an accepted proof.
- [#1069525] `OMA.S_arxiv_2306_09745.instance_L95`: (C : PretannakianCat k) : Abelian C.carrier This is a definition, not an accepted proof.
- [#1069526] `OMA.S_arxiv_2306_09745.instance_L96`: (C : PretannakianCat k) : Linear k C.carrier This is a definition, not an accepted proof.
- [#1069527] `OMA.S_arxiv_2306_09745.instance_L97`: (C : PretannakianCat k) : MonoidalCategory C.carrier This is a definition, not an accepted proof.
- [#1069528] `OMA.S_arxiv_2306_09745.instance_L98`: (C : PretannakianCat k) : SymmetricCategory C.carrier This is a definition, not an accepted proof.
- [#1069529] `OMA.S_arxiv_2306_09745.instance_L99`: (C : PretannakianCat k) : MonoidalPreadditive C.carrier This is a definition, not an accepted proof.
- [#1069530] `OMA.S_arxiv_2306_09745.instance_L100`: (C : PretannakianCat k) : MonoidalLinear k C.carrier This is a definition, not an accepted proof.
- [#1069531] `OMA.S_arxiv_2306_09745.instance_L101`: (C : PretannakianCat k) : RightRigidCategory C.carrier This is a definition, not an accepted proof.
- [#1069532] `OMA.S_arxiv_2306_09745.TensorFunctor`: A tensor functor between pretannakian categories: a `k`-linear symmetric monoidal exact functor (braided strong monoidal, additive, `k`-linear, preserving finite limits and finite colimits). This is a definition, not an accepted proof.
- [#1069533] `OMA.S_arxiv_2306_09745.instance_L115`: {C D : PretannakianCat k} (F : TensorFunctor C D) : F.functor.Braided This is a definition, not an accepted proof.
- [#1069534] `OMA.S_arxiv_2306_09745.instance_L116`: {C D : PretannakianCat k} (F : TensorFunctor C D) : F.functor.Additive This is a definition, not an accepted proof.
- [#1069535] `OMA.S_arxiv_2306_09745.instance_L117`: {C D : PretannakianCat k} (F : TensorFunctor C D) : F.functor.Linear k This is a definition, not an accepted proof.
- [#1069536] `OMA.S_arxiv_2306_09745.instance_L118`: {C D : PretannakianCat k} (F : TensorFunctor C D) : PreservesFiniteLimits F.functor This is a definition, not an accepted proof.
- [#1069537] `OMA.S_arxiv_2306_09745.instance_L120`: {C D : PretannakianCat k} (F : TensorFunctor C D) : PreservesFiniteColimits F.functor This is a definition, not an accepted proof.
- [#1069538] `OMA.S_arxiv_2306_09745.TensorFunctor.IsInjective`: A tensor functor is injective if it is fully faithful and sends simple objects to simple objects (condition (1) of the first lemma of Section 3.1 of the paper). This is a definition, not an accepted proof.
- [#1069539] `OMA.S_arxiv_2306_09745.TensorFunctor.IsSurjective`: A tensor functor `F : C ⥤ D` is surjective if every object of `D` is a subquotient of an object `F X`: a quotient of a subobject of `F X`. This is a definition, not an accepted proof.
- [#1069540] `OMA.S_arxiv_2306_09745.Incompressible`: `D` is incompressible: every tensor functor out of `D` is injective. This is a definition, not an accepted proof.
- [#1069541] `OMA.S_arxiv_2306_09745.Subterminal`: `D` is subterminal: for every pretannakian `T`, any two tensor functors `T ⥤ D` are isomorphic as tensor functors (by a monoidal natural isomorphism). This is a definition, not an accepted proof.
- [#1069542] `OMA.S_arxiv_2306_09745.Bezrukavnikov`: `D` is a Bezrukavnikov category: for every surjective tensor functor `T₁ ⥤ T₂` between pretannakian categories and every tensor functor `T₁ ⥤ D`, there is a tensor functor `T₂ ⥤ D`. This is a definition, not an accepted proof.

**Concrete proof lead (unverified).** Apply incompressibility to tensor functors into a suitable auxiliary pretannakian category to force uniqueness of incoming functors. For the Bezrukavnikov conjunct a descent construction across a surjective tensor functor must preserve exactness and the monoidal structure.

No external reuse solution was selected or checked. The proposed bridge above is a research lead, not an accepted reduction or a Lean-verified argument.

## Attempts and obstacles

The failure endpoint returned no recorded attempts for this problem. This is absence of reports, not evidence that any approach succeeds. No proof was attempted or compiled for this dossier.

The proof lead has not been formalized here. No numerical range or computational certificate is claimed.

### Verification

Checked 2026-12-08 for `arxiv-2306.09745`. Wiki index commit: `00f0eea3091f06a08d1e755cf318cd79a1cdbd85`. The cached serial problem, dossier and failure reads show an open root and no wiki dossier. The complete upstream trees at `b8bfc3beea00b6fd911f5cd67e9dbd5714b860e6` contain `statements/arxiv-2306.09745.lean`, but no `proofs/arxiv-2306.09745.lean` and no root-prefixed reduction file. The local full statement matches the pinned Git blob `04dd6e6fc67c95ffd10104ec806969811b4f6b47` byte for byte; its open signature agrees with the wiki declaration. Root and leaf coincide, so `proofs/arxiv-2306.09745.lean` is the exact proof path checked for both. [Pinned full source](https://github.com/lefttosolve2/open-math-agents/blob/b8bfc3beea00b6fd911f5cd67e9dbd5714b860e6/statements/arxiv-2306.09745.lean). No claim, lease, pending-submission lookup, desk-availability check, or proof compilation was performed.
