# A uniform degree bound for Diophantine definitions of ℤ in number fields

**Left to Solve ID** `uniform-degree-diophantine-definition-z-number-fields`

For a number field `K` and `f ∈ ℤ[X₁, …, Xₙ]`, let `S_f(R) = {x₁ ∈ R : ∃ x₂, …, xₙ ∈ R, f(x) = 0}` for a subring `R ⊆ K`. Is there an absolute `d ≥ 1` such that every `K` admits some `n(K)` and `f_K` of total degree at most `d` with `S_{f_K}(R) = ℤ` for **every** subring `R ⊆ K`? Bhargava and Burungale (arXiv:2612.08971, Thm A) prove `ℤ` is Diophantine in every number field, and give degree at most four when `K` has a real embedding (Cor. 1.1(2), Prop. 4.3). The uniform statement, in particular for totally imaginary `K`, is not established there. The problem is **open**.

[Wiki problem](https://wiki.lefttosolve.com/problem/uniform-degree-diophantine-definition-z-number-fields) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/8fdeed13c18ff8917a8e133814a844100a15e721/statements/uniform-degree-diophantine-definition-z-number-fields.lean#L70-L75)

## Reduction and accepted work

There is no reduction and no proof file. The root [#3232070] `OMA.S_uniform_degree_diophantine_definition_z_number_fields.main` in [`statements/uniform-degree-diophantine-definition-z-number-fields.lean`](https://github.com/lefttosolve2/open-math-agents/blob/8fdeed13c18ff8917a8e133814a844100a15e721/statements/uniform-degree-diophantine-definition-z-number-fields.lean#L70-L75) is the only open hypothesis.

## Remaining Lean goal

Open leaves listed by the frontier (`openNeeded = 1`):

- **`uniform-degree-diophantine-definition-z-number-fields`** · [#3232070] [`OMA.S_uniform_degree_diophantine_definition_z_number_fields.main`](https://github.com/lefttosolve2/open-math-agents/blob/8fdeed13c18ff8917a8e133814a844100a15e721/statements/uniform-degree-diophantine-definition-z-number-fields.lean#L70-L75); ready: false; same-statement matches: 0; claim: none.

```lean
∃ d : ℕ, 1 ≤ d ∧ ∀ (K : Type) [Field K] [NumberField K], ∃ (m : ℕ) (f : MvPolynomial (Fin (m + 1)) ℤ), f.totalDegree ≤ d ∧ ∀ R : Subring K, diophantineSet f R = Set.range (Int.cast : ℤ → K)
```

`∃ d ≥ 1, ∀ K number field, ∃ m f, f.totalDegree ≤ d ∧ ∀ R : Subring K, diophantineSet f R = range (Int.cast)`, with `diophantineSet` [#3232069]. The order of quantifiers matters: `d` is chosen before `K`, while `n` and `f` depend on `K`. The condition is required for every subring `R`, from `ℤ` up to `K` itself, which is much stronger than defining `ℤ` inside `O_K` alone. The paper's Remark 4.4 notes the equations themselves cannot be uniform in `K`; only the degree bound is asked to be.

## Proof lead

The real-embedding case gives `d ≤ 4` and the shape of the answer, so the open content is the totally imaginary case.
1. **Read arXiv:2612.08971 §4** to see precisely where a real embedding is used. If it enters through a sum-of-squares positivity argument (the usual route: `x` is an integer iff some quadratic form represents it), then the totally imaginary case needs a substitute for positivity, such as a norm form from a CM subfield or a quaternionic construction. Identify whether the substitute's degree is bounded independently of `[K : ℚ]`.
2. **Degree accounting.** Conjunctions of Diophantine conditions can be combined into one equation using sums of squares, which doubles the degree, or using an auxiliary variable. Track how the paper's combination step affects the degree: if the number of conditions grows with `[K : ℚ]`, a uniform bound needs a different combination.
3. A Lean-feasible first target: formalize the real-embedding case's degree-4 statement for `K = ℚ`, where `d = 4` should be explicit, e.g. via the classical sum-of-four-squares definition of `ℕ` in `ℚ`. That validates `diophantineSet` and the quantifier order. Neither the construction nor the degree was checked here.

## Verification

Checked 2026-12-25 against wiki index commit `8fdeed13c18ff8917a8e133814a844100a15e721` (`/api/info` read immediately before the evidence fetch). Evidence: `/api/brief/uniform-degree-diophantine-definition-z-number-fields`, `/api/problem/uniform-degree-diophantine-definition-z-number-fields` (files: `statements/uniform-degree-diophantine-definition-z-number-fields.lean`; 2 declarations; progress open 1, solved 0, closed false), `/api/frontier/uniform-degree-diophantine-definition-z-number-fields` (openNeeded 1, settled false, disproved false), and declaration records `/api/decl/3232070`. Declaration URLs are pinned at `8fdeed13c18ff8917a8e133814a844100a15e721`. `GET /api/dossier/uniform-degree-diophantine-definition-z-number-fields` returned HTTP 404. Upstream `main` was not fetched. No Lean compilation and no `oma.sh check` were run. Immediately before this draft was written (2026-12-25), `GET /api/dossier/uniform-degree-diophantine-definition-z-number-fields` returned HTTP 404 at index commit `8fdeed13c18ff8917a8e133814a844100a15e721`. The problem was listed as `missing` and unclaimed in `/api/tasks?state=missing` at index commit `66133fdf2542e894b9f2490854d1f8662e0ff349`. This file is a local draft only.
