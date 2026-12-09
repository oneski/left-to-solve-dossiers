# arxiv-2106.06262

**Left to Solve ID** `arxiv-2106.06262`

## Summary

Prove the two families of colored partition product identities in their finite coefficient form, including their boundary frequencies and multiplicities.

[Wiki problem](https://wiki.lefttosolve.com/problem/arxiv-2106.06262) · [Pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/00f0eea3091f06a08d1e755cf318cd79a1cdbd85/statements/arxiv-2106.06262.lean#L97-L100)

## Reduction tree

The current problem response contains only `statements/arxiv-2106.06262.lean`, with one open theorem and no solved declaration. The route is therefore the root `arxiv-2106.06262` itself [#1067128]; no accepted reduction or proof is indexed here. Proving this declaration would close the root directly.

## Open hypotheses

The only open node is `arxiv-2106.06262`, declaration `OMA.S_arxiv_2106_06262.main` [#1067128] ([declaration record](https://wiki.lefttosolve.com/api/decl/1067128)). Its complete indexed signature is:

```lean
(∀ (ℓ : ℕ) (k : Fin (ℓ + 1) → ℕ), 2 ≤ ℓ → 0 < ∑ i, k i → oddWidthIdentity k) ∧
    (∀ (ℓ : ℕ) (k : Fin (ℓ + 1) → ℕ), 1 ≤ ℓ → 0 < ∑ i, k i → evenWidthIdentity k)
```

All assumptions and conclusions above belong to the [pinned source](https://github.com/lefttosolve2/open-math-agents/blob/00f0eea3091f06a08d1e755cf318cd79a1cdbd85/statements/arxiv-2106.06262.lean#L97-L100); no sibling hypothesis is substituted for this target.

## Useful lemmas

The indexed context is definitional, not an accepted proof of the target. In particular:

- `OMA.S_arxiv_2106_06262.oddWidthIdentity` [#1067126] ([pinned source](https://github.com/lefttosolve2/open-math-agents/blob/00f0eea3091f06a08d1e755cf318cd79a1cdbd85/statements/arxiv-2106.06262.lean#L79-L85)): Conjecture 3.3. The odd-width numerator has one further copy of each residue of D(s₀,…,sℓ). The denominator has one further factor at odd j.
- `OMA.S_arxiv_2106_06262.evenWidthIdentity` [#1067127] ([pinned source](https://github.com/lefttosolve2/open-math-agents/blob/00f0eea3091f06a08d1e755cf318cd79a1cdbd85/statements/arxiv-2106.06262.lean#L89-L93)): Conjecture 4.1, equation (4.7). Both the period and the two product multiplicities are those of the even-width array.
- `OMA.S_arxiv_2106_06262.Frequencies` [#1067115] ([pinned source](https://github.com/lefttosolve2/open-math-agents/blob/00f0eea3091f06a08d1e755cf318cd79a1cdbd85/statements/arxiv-2106.06262.lean#L11-L11)): The row colors distinguish occurrences of the same positive part. At weight `n`, all part sizes and all their frequencies are at most `n`.
- `OMA.S_arxiv_2106_06262.boundary` [#1067116] ([pinned source](https://github.com/lefttosolve2/open-math-agents/blob/00f0eea3091f06a08d1e755cf318cd79a1cdbd85/statements/arxiv-2106.06262.lean#L16-L18)): Rows are numbered from the top. Odd-part rows carry kℓ, k_{ℓ−1}, … at their left ends. In even width the last (even-part) row carries k₀. Other even-part rows have zero there. See (3.8) and (4.6).
- `OMA.S_arxiv_2106_06262.entry` [#1067117] ([pinned source](https://github.com/lefttosolve2/open-math-agents/blob/00f0eea3091f06a08d1e755cf318cd79a1cdbd85/statements/arxiv-2106.06262.lean#L22-L25)): A path coordinate is the part size plus one. Its first allowed value is 0 on an odd-part row and 1 on an even-part row.
- `OMA.S_arxiv_2106_06262.admissible` [#1067118] ([pinned source](https://github.com/lefttosolve2/open-math-agents/blob/00f0eea3091f06a08d1e755cf318cd79a1cdbd85/statements/arxiv-2106.06262.lean#L30-L35)): The positive cells have sizes 1,3,… on row zero, 2,4,… on row one, and so on. Every full downward path in the extended array satisfies the level bound, including paths that visit initial frequencies.

Use the definitions in this statement namespace when developing the lead; identically named functions in other problems are not automatically interchangeable.

Proposed lead (unverified): Translate admissible colored frequencies into a character or generating-series model, then prove coefficient equality separately for odd and even widths. The bridge must preserve repeated congruence residues, boundary frequencies, and finite truncations at every degree N. This is a proposed route, not a Lean-checked argument or a submitted reuse proof.

## Attempts and obstacles

The [failure lookup](https://wiki.lefttosolve.com/api/failures?target=arxiv-2106.06262) returned an empty `items` list. This is evidence of no recorded report in that response, not evidence that the proposed approach has succeeded.

The specific unresolved bridge is the step identified in the proposed lead. No proof attempt, computational range, or official Lean proof-checker result is claimed in this dossier.

### Verification

Checked on 2026-12-08. Wiki index commit: `00f0eea3091f06a08d1e755cf318cd79a1cdbd85` (build `not fetched after index rebuild`). Upstream main snapshot: `b8bfc3beea00b6fd911f5cd67e9dbd5714b860e6`. The complete local statement `statements/arxiv-2106.06262.lean` has Git blob `d24319529198ca3813039e43ec375903929104a2`, matching the pinned upstream statement tree, and its root signature matches the wiki declaration [#1067128]. [Upstream statement at the checked revision](https://github.com/lefttosolve2/open-math-agents/blob/b8bfc3beea00b6fd911f5cd67e9dbd5714b860e6/statements/arxiv-2106.06262.lean).

The untruncated upstream proof tree has no `proofs/arxiv-2106.06262.lean`; root and leaf are the same node, so this is also the exact leaf proof path checked. The reduction tree has no `arxiv-2106.06262.R*` entry. The dossier endpoint reported no wiki dossier, and no local dossier existed when this file was created. Problem, dossier, and failures were read serially through the shared GET helper. Pending submissions and desk availability were not checked; absence of an indexed proof does not establish desk availability. No claim or submission was made.
