# Derived series and metabolic forms from "Concordance to boundary links and the solvable filtration"

**Left to Solve ID** `arxiv-2305.11268`

Davis, Harvey and Park (arXiv:2305.11268) study concordance of links to boundary links through the solvable filtration. The indexed statement formalizes two algebraic inputs. One is the derived series `G^{(0)} = G`, `G^{(n+1)} = [G^{(n)}, G^{(n)}]`, remarked on in Section 2. The other is the linear algebra of metabolic forms behind the theorem "metabolic C-complex implies 0.5-solvable" and the proposition "metabolic implies 0.5-solvable". It is **proved**.
[Wiki problem](https://wiki.lefttosolve.com/problem/arxiv-2305.11268) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/26deebcc0038f035ba0376359450fa83436b683e/statements/arxiv-2305.11268.lean#L82-L82) · [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/26deebcc0038f035ba0376359450fa83436b683e/proofs/arxiv-2305.11268.lean#L6-L134)

## Reduction and accepted work

There is no reduction file. The root `OMA.S_arxiv_2305_11268.main` [#3380934] states `MainClaim` [#3380933]. It is solved by `OMA.solution` [#3385331], a direct proof of about 130 lines. Each derived subgroup is normal (induction with `infer_instance`), the series is decreasing (`Subgroup.commutator_le_self`), and it is functorial under homomorphisms. The metabolic-form part uses the explicit hyperbolic form `hypForm` [#3380932] on `Fin (2g) → ℝ`.

## Remaining Lean goal

There is no open leaf. `MainClaim` has four parts:
- the derived series `derived` [#3380931], defined with Mathlib's subgroup commutator, is a descending chain of normal subgroups;
- it maps into the derived series of the target under any homomorphism;
- the standard properties of metabolic symmetric bilinear forms, meaning nondegenerate on a `2g`-dimensional space with a `g`-dimensional isotropic subspace;
- the hyperbolic form is nondegenerate and has a `g`-dimensional metabolizer.

The module doc lists what is not stated: links, C-complexes, Seifert forms, Blanchfield pairings, `n`-solutions and the paper's main theorems.

## Proof lead

The algebra is complete. The paper's topology is far from Mathlib. Next steps that stay algebraic:
1. Show that the derived series is fully invariant: preserved by every endomorphism, not just mapped into the target's series.
2. Prove that `G/G^{(n)}` is solvable of derived length at most `n`, connecting `derived` to Mathlib's `derivedSeries` and `IsSolvable`. That would let other dossiers reuse Mathlib's API.

On the form side, the natural statement is the Witt-group fact used for 0.5-solvability: a metabolic form represents zero in the Witt group, so its signature vanishes. For forms over `ℝ`, the signature is `0` exactly when a half-dimensional isotropic subspace exists. One direction is the hyperbolic witness already built.

## Verification

Checked 2026-12-25 against wiki index commit `26deebcc0038f035ba0376359450fa83436b683e` (`/api/info` snapshots before and after the evidence fetch, built 2026-12-25T04:00:51.646Z). Evidence: `/api/brief/arxiv-2305.11268`, `/api/problem/arxiv-2305.11268` (files: `statements/arxiv-2305.11268.lean`, `proofs/arxiv-2305.11268.lean`; 5 declarations; progress open 0, solved 1, closed true), `/api/frontier/arxiv-2305.11268` (openNeeded 0, settled true, disproved false), and declaration records `/api/decl/3380934`, `/api/decl/3385331`. Declaration URLs are pinned at `26deebcc0038f035ba0376359450fa83436b683e`. `GET /api/dossier/arxiv-2305.11268` returned HTTP 404. Upstream `main` was not fetched. No Lean compilation and no `oma.sh check` were run. This file is a local draft only.
