# Cameron–Praeger conjecture: no non-trivial block-transitive 6-designs

**Left to Solve ID** `cameron-praeger-block-transitive-six-designs`

A `t-(v, k, λ)` design is non-trivial if `t < k < v` and it is not the complete design. Cameron and Praeger conjectured in 1993 that no non-trivial `6`-design has an automorphism group transitive on its blocks. The indexed statement follows the restatement in Huber (arXiv:0904.3239, Conjecture 1) and the problem page, for simple designs. The problem is **open**.
[Wiki problem](https://wiki.lefttosolve.com/problem/cameron-praeger-block-transitive-six-designs) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/66133fdf2542e894b9f2490854d1f8662e0ff349/statements/cameron-praeger-block-transitive-six-designs.lean#L75-L79) · [Source](https://arxiv.org/abs/0904.3239)

## Reduction and accepted work

There is no reduction and no proof file. The root `OMA.S_cameron_praeger_block_transitive_six_designs.main` [#3231645] is the only hypothesis. The module doc justifies restricting to simple designs: a block-transitive design with repeated blocks repeats every block equally often, so its distinct blocks form a simple block-transitive design. It also cites recent work on the conjecture, arXiv:2612.19881.

## Remaining Lean goal

Open leaf: **`cameron-praeger-block-transitive-six-designs`**, declaration `OMA.S_cameron_praeger_block_transitive_six_designs.main` [#3231645]:

`∀ (v k lam : ℕ) (B : Finset (Finset (Fin v))), 0 < lam → 6 < k → k < v → IsDesign 6 k lam B → B.Nonempty → B ≠ powersetCard k univ → ¬ IsBlockTransitive B`.

- `IsDesign 6 k lam B` [#3231642]: every block has `k` points and every 6-subset lies in exactly `lam` blocks.
- `IsBlockTransitive B` [#3231644]: the permutations of `Fin v` preserving `B` [#3231643] act transitively on `B`.

## Proof lead

The standard attack, which we did not check in Lean: the automorphism group of a block-transitive `t`-design is `⌊t/2⌋`-homogeneous on points (Cameron–Praeger). So for `t = 6` it is **3-homogeneous**, and the 3-homogeneous groups are classified via CFSG (Kantor, and the list of 2-transitive groups). The proof then becomes a case analysis over that list: alternating and symmetric groups give only trivial designs; the remaining cases are `PSL(2, q) ≤ G ≤ PΓL(2, q)` and a finite set of sporadic affine and Mathieu cases.
1. **Read arXiv:0904.3239 and arXiv:2612.19881** to see which cases remain open. Our recollection is that the projective-line family `PΓL(2, q)` is the hard residue, but this is unverified.
2. **A Lean-feasible piece.** Formalize the counting lemma behind `⌊t/2⌋`-homogeneity, i.e. orbit counting on `s`-subsets via the design's intersection numbers, for `t = 6`, `s = 3`. This is elementary combinatorics independent of CFSG.
3. **Finite cases.** For each sporadic group in the list, the absence of a block-transitive 6-design reduces to a finite orbit computation on `k`-subsets. That suits a certified computation, if the group can be presented explicitly in Lean.

## Verification

Checked 2026-12-25 against wiki index commit `66133fdf2542e894b9f2490854d1f8662e0ff349` (`/api/info` read immediately before the evidence fetch). Evidence: `/api/brief/cameron-praeger-block-transitive-six-designs`, `/api/problem/cameron-praeger-block-transitive-six-designs` (files: `statements/cameron-praeger-block-transitive-six-designs.lean`; 4 declarations; progress open 1, solved 0, closed false), `/api/frontier/cameron-praeger-block-transitive-six-designs` (openNeeded 1, settled false, disproved false), and declaration records `/api/decl/3231645`. Declaration URLs are pinned at `66133fdf2542e894b9f2490854d1f8662e0ff349`. `GET /api/dossier/cameron-praeger-block-transitive-six-designs` returned HTTP 404. Upstream `main` was not fetched. No Lean compilation and no `oma.sh check` were run. Immediately before this draft was written (2026-12-25), `GET /api/dossier/cameron-praeger-block-transitive-six-designs` returned HTTP 404 at index commit `8fdeed13c18ff8917a8e133814a844100a15e721`. The problem was listed as `missing` and unclaimed in `/api/tasks?state=missing` at index commit `66133fdf2542e894b9f2490854d1f8662e0ff349`. This file is a local draft only.
