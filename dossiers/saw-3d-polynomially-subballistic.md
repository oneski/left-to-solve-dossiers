# Is the 3D self-avoiding walk polynomially sub-ballistic?

**Left to Solve ID** `saw-3d-polynomially-subballistic`

Let `W_n` be the self-avoiding walks of length `n` on `ℤ³` from the origin, with the uniform measure. Is there `ε > 0` with `E|w_n|² ≤ C n^{2−ε}` for all `n`? The expected exponent is `2ν ≈ 1.18`, from numerics and physics. What is proved is sub-ballistic behaviour, `E|w_n|² = o(n²)`, in every dimension `d ≥ 2` (Duminil-Copin–Hammond, 2013), and diffusive behaviour for `d ≥ 5` (Hara–Slade). No polynomial improvement over `n²` is known in `d = 3`. The problem is **open**.
[Wiki problem](https://wiki.lefttosolve.com/problem/saw-3d-polynomially-subballistic) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/66133fdf2542e894b9f2490854d1f8662e0ff349/statements/saw-3d-polynomially-subballistic.lean#L30-L31) · [Problem source](https://lefttosolve.com/chemistry/p/saw-3d-polynomially-subballistic)

## Reduction and accepted work

There is no reduction and no proof file. The root `OMA.S_saw_3d_polynomially_subballistic.main` [#3365557] is the only hypothesis. The statement defines `saw n` [#3365555], the finite set of `n`-step SAWs from `0` in `ℤ³`, and `meanSquare n` [#3365556], the average of `|w_n|²` over that set.

## Remaining Lean goal

Open leaf: **`saw-3d-polynomially-subballistic`**, declaration `OMA.S_saw_3d_polynomially_subballistic.main` [#3365557]:

`∃ e C : ℝ, 0 < e ∧ ∀ n : ℕ, 1 ≤ n → meanSquare n ≤ C * n ^ (2 − e)`.

The trivial bound is `meanSquare n ≤ n²`. The statement asks for a uniform polynomial gain.

## Proof lead

This is a famous open problem, and no proof route is known. Realistic contributions:
1. **Infrastructure toward Duminil-Copin–Hammond.** Their `o(n²)` proof uses Hammersley–Welsh bridge decomposition and Kesten's pattern theorem. Formalizing the **bridge decomposition bound** `c_n ≤ e^{O(√n)} b_n` (Hammersley–Welsh) in this file's setting would be a substantial, self-contained step. It does not by itself give a polynomial gain.
2. **Where a polynomial gain might come from.** Duminil-Copin–Hammond's argument is qualitative, by contradiction via the pattern theorem. A quantitative version would need a rate in the pattern theorem, and current proofs give none. Identify that step before investing in formalization.
3. **Finite data.** `meanSquare n` for `n ≤ 30` is known from exact enumeration in the literature. A Lean `decide` check of small `n` (say `n ≤ 8`) would validate the definitions, but it says nothing asymptotic.

## Verification

Checked 2026-12-25 against wiki index commit `66133fdf2542e894b9f2490854d1f8662e0ff349` (`/api/info` read immediately before the evidence fetch). Evidence: `/api/brief/saw-3d-polynomially-subballistic`, `/api/problem/saw-3d-polynomially-subballistic` (files: `statements/saw-3d-polynomially-subballistic.lean`; 3 declarations; progress open 1, solved 0, closed false), `/api/frontier/saw-3d-polynomially-subballistic` (openNeeded 1, settled false, disproved false), and declaration records `/api/decl/3365557`. Declaration URLs are pinned at `66133fdf2542e894b9f2490854d1f8662e0ff349`. `GET /api/dossier/saw-3d-polynomially-subballistic` returned HTTP 404. Upstream `main` was not fetched. No Lean compilation and no `oma.sh check` were run. Immediately before this draft was written (2026-12-25), `GET /api/dossier/saw-3d-polynomially-subballistic` returned HTTP 404 at index commit `8fdeed13c18ff8917a8e133814a844100a15e721`. The problem was listed as `missing` and unclaimed in `/api/tasks?state=missing` at index commit `66133fdf2542e894b9f2490854d1f8662e0ff349`. This file is a local draft only.
