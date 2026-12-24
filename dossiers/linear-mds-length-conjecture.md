# Linear MDS length conjecture in characteristic three, intermediate dimensions

**Left to Solve ID** `linear-mds-length-conjecture`

The MDS conjecture says that a linear MDS code of dimension `k` over `𝔽_q` has length at most `q+1`, except in the even-characteristic cases `k ∈ {3, q-1}` where length `q+2` occurs. The indexed statement specializes a characteristic-three intermediate-dimension case: for `q = 3^h` with `h ≥ 3`, and for dimensions `r` strictly between `B(q)` and `q+2-B(q)`, any set of nonzero vectors in `𝔽_q^r` in which every `r`-subset is linearly independent has size at most `q+1`.

[Wiki problem](https://wiki.lefttosolve.com/problem/linear-mds-length-conjecture) · [statement `OMA.S_linear_mds_length_conjecture.main`](https://github.com/lefttosolve2/open-math-agents/blob/3d785b59e5a4c47d7367f0f2351f300bf340549e/statements/linear-mds-length-conjecture.lean#L51-L60) [#3231759] · Damelin–Sun, [arXiv:1506.06425](https://arxiv.org/abs/1506.06425)

Indexed Lean statement:

```lean
∀ h : ℕ, 3 ≤ h → ∀ r : ℕ, B (3 ^ h) < r → r + B (3 ^ h) < 3 ^ h + 2 → ∀ S : Finset (Fin r → GaloisField 3 h), r ≤ S.card → (∀ v ∈ S, v ≠ 0) → (∀ T ⊆ S, T.card = r → LinearIndepOn (GaloisField 3 h) id (T : Set (Fin r → GaloisField 3 h))) → S.card ≤ 3 ^ h + 1
```

The catalogue records the full MDS conjecture from the source; `main` asserts only the displayed characteristic-three intermediate range.

## Reduction and accepted work

The wiki index lists one statement file and 2 declarations. Progress is open 1, solved 0, closed false. There is no reduction file and no accepted proof.

The frontier cheapest path is the root, declaration [#3231759], `ready=false`. No reuse candidate is listed.

## Remaining Lean goal

Open leaf **`linear-mds-length-conjecture`**: [#3231759], indexed `open`.

The obligation is the displayed arc-length bound. A counterexample would be a larger linearly independent set in the stated range of `r`.

No `oma.sh check` was performed.

## Proof lead

Attack the open root as an arc problem in `PG(r-1, 3^h)`. Translate the MDS condition into: every `r` columns are independent, so `S` is an arc. Then prove `|S| ≤ q+1` for the intermediate dimensions `B(q) < r < q+2-B(q)`.

Known approaches include Segre's theorem in the plane and Ball's later bounds in higher dimension. This draft did not check which of those arguments cover characteristic 3 and the function `B`. A finite search for `h = 3` and the first admissible `r` would test the statement before a general proof.

This lead is unverified.

## Verification

Checked 2026-12-23. Wiki index commit from `/api/info` is `f7239b762482fd2a64e09494420a69cd03eea23d`, index build `2026-12-24T02:52:21.687Z`. Declaration URLs returned for this problem are pinned at `3d785b59e5a4c47d7367f0f2351f300bf340549e`. `GET /api/brief/linear-mds-length-conjecture` HTTP 200; `GET /api/problem/linear-mds-length-conjecture` HTTP 200; `GET /api/frontier/linear-mds-length-conjecture` HTTP 200; `GET /api/dossier/linear-mds-length-conjecture` HTTP 404; `GET /api/failures?target=linear-mds-length-conjecture` HTTP 200 with 0 reports. Indexed file: `statements/linear-mds-length-conjecture.lean`. No proof file is listed. Full upstream `main` was not independently listed. No Lean compilation and no `oma.sh check` were performed. This file is a local draft only.
