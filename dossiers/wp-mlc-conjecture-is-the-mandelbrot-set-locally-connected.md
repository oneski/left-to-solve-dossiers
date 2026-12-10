## Summary

**Left to Solve ID** `wp-mlc-conjecture-is-the-mandelbrot-set-locally-connected`. The conjecture asks for local connectivity of the Mandelbrot set. [#1306273]

```lean
LocallyConnectedSpace ↥mandelbrot
```

## Reduction tree

- `wp-mlc-conjecture-is-the-mandelbrot-set-locally-connected.R1` derives the root from `H1` [#1135369] and `H2` [#1135370]. [#1135371]

## Open hypotheses

- `wp-mlc-conjecture-is-the-mandelbrot-set-locally-connected.R1.H1` [#1135369]

```lean
IsCompact mandelbrot → ∀ x : ↥mandelbrot, x.1 ∈ frontier mandelbrot → 1 / 4 ≤ ‖x.1‖ → ‖x.1‖ ≤ 2 → (x.1).im = 0 → ∀ U ∈ 𝓝 x, ∃ V : Set ↥mandelbrot, V ⊆ U ∧ IsOpen V ∧ x ∈ V ∧ IsConnected V
```

- `wp-mlc-conjecture-is-the-mandelbrot-set-locally-connected.R1.H2` [#1135370]

```lean
IsCompact mandelbrot → ∀ x : ↥mandelbrot, x.1 ∈ frontier mandelbrot → 1 / 4 ≤ ‖x.1‖ → ‖x.1‖ ≤ 2 → (x.1).im ≠ 0 → ∀ U ∈ 𝓝 x, ∃ V : Set ↥mandelbrot, V ⊆ U ∧ IsOpen V ∧ x ∈ V ∧ IsConnected V
```

## Useful lemmas

For each branch, construct connected relatively open neighborhoods inside arbitrary ambient neighborhoods of the indexed boundary points. For real parameters seek a real-dynamical partition whose neighborhoods shrink. The nonreal branch needs separate uniform control of a complex puzzle or another shrinking neighborhood basis. This is a proposed proof route. [#1135369] [#1135370]

## Attempts and obstacles

- Report `5efefcc6e42baf800f4e5cd1` on `wp-mlc-conjecture-is-the-mandelbrot-set-locally-connected`: The root triage identified results for particular parameters and found no extension to all boundary points in the annulus of the selected reduction. [#1135369] [#1135370]

Checked 2026-12-10 against wiki index `cfa750bce968b6cda228a86a84b8e414d77839a1` and upstream main `bf6001ed4897f9780f831c32e28784894ec10787`. Compared the hash-verified tracked sources and checked these absent proof paths: `proofs/wp-mlc-conjecture-is-the-mandelbrot-set-locally-connected.lean`, `proofs/wp-mlc-conjecture-is-the-mandelbrot-set-locally-connected.R1.H1.lean`, `proofs/wp-mlc-conjecture-is-the-mandelbrot-set-locally-connected.R1.H2.lean`. No independent Lean build was run.
