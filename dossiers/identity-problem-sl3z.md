# The identity problem for SL(3, ℤ)

**Left to Solve ID** `identity-problem-sl3z`

Given a finite set of matrices in `SL(3, ℤ)`, can some nonempty product of them, with repetition allowed, equal the identity? The indexed statement asks whether this identity problem is decidable, stated as `ComputablePred IdentityProblem`, with the source cited as arXiv:2309.10943. For comparison, as recalled here without a check: the problem is decidable in `SL(2, ℤ)` and undecidable in `SL(4, ℤ)`, which contains `F₂ × F₂` (Bell–Potapov). `SL(3, ℤ)` is the open intermediate case.
[Wiki problem](https://wiki.lefttosolve.com/problem/identity-problem-sl3z) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/7fb0f6d227202f1c09580199866a508570c2cd4b/statements/identity-problem-sl3z.lean#L34-L35)

## Reduction and accepted work

There is no reduction file and no proof file. The root `OMA.S_identity_problem_sl3z.main` [#3323215] is open. The statement file defines `IdentityProblem` on some encoding of finite matrix sets. This draft saw only the theorem line, not the definition or the encoding.

## Remaining Lean goal

The open leaf is `identity-problem-sl3z`, declaration [#3323215]: `ComputablePred IdentityProblem`. Before any work, read the definition to confirm three things: inputs are finite lists of `3×3` integer matrices of determinant 1, products must be nonempty, and malformed inputs are handled.

## Proof lead

Settling the leaf in either direction would resolve an open problem. Partial routes that the literature points to, recalled here without a check: decidability is known for the Heisenberg group `H₃(ℤ) ≤ SL(3, ℤ)` and for some other nilpotent and metabelian subgroups. Undecidability would need an embedding of a known-undecidable semigroup problem. `F₂ × F₂` does not embed in `SL(3, ℤ)` in the obvious way, which is why the `SL(4)` argument does not transfer. A formal contribution short of the leaf is to prove `ComputablePred` for the restriction of the problem to upper unitriangular matrices (`H₃(ℤ)`), where the identity problem reduces to linear-integer feasibility. That is a decidable theory, but Mathlib lacks Presburger arithmetic as a computable decision procedure, so even this is substantial.

## Verification

Checked 2026-12-24 against wiki index commit `7fb0f6d227202f1c09580199866a508570c2cd4b` (nearest `/api/info` snapshot, built 2026-12-25T03:21:15.254Z). Evidence: `/api/brief/identity-problem-sl3z`, `/api/problem/identity-problem-sl3z` (files: `statements/identity-problem-sl3z.lean`; 3 declarations; progress open 1, solved 0, closed false), `/api/frontier/identity-problem-sl3z` (openNeeded 1, settled false, disproved false), and declaration records `/api/decl/3323215`. Declaration URLs are pinned at `7fb0f6d227202f1c09580199866a508570c2cd4b`. `GET /api/dossier/identity-problem-sl3z` returned HTTP 404. Upstream `main` was not fetched. No Lean compilation and no `oma.sh check` were run. This file is a local draft only.
