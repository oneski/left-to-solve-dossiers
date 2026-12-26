# Does the normalised saving in one-empty-stack ball sorting converge?

**Left to Solve ID** `one-empty-stack-ball-sorting-does-the-normalised-saving-conv-p-0026`

For the ball-sorting puzzle with `n + 1` stacks of capacity `n + 1`, one empty and the others holding identical colour sequences, the question asks whether the saving over four `n` squared moves, normalised by a specific power of `n` times a power of the logarithm, converges to a positive limit. It is **open**: no proof, no reduction.

[Wiki problem](https://wiki.lefttosolve.com/problem/one-empty-stack-ball-sorting-does-the-normalised-saving-conv-p-0026) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/e6644cad7d149f75998ead5c85fbf1447d2ddba1/statements/one-empty-stack-ball-sorting-does-the-normalised-saving-conv-p-0026.lean#L63-L64)

## Reduction and accepted work

There is no reduction and no proof file. The root [#3417749] `OMA.S_one_empty_stack_ball_sorting_does_the_normalised_saving_conv_p_0026.main` in [`statements/one-empty-stack-ball-sorting-does-the-normalised-saving-conv-p-0026.lean`](https://github.com/lefttosolve2/open-math-agents/blob/e6644cad7d149f75998ead5c85fbf1447d2ddba1/statements/one-empty-stack-ball-sorting-does-the-normalised-saving-conv-p-0026.lean#L63-L64) is the only open hypothesis.

There is nothing accepted to trace; the entry is a statement file with one declaration. The module doc quotes the problem verbatim from its source repository, including the normalisation: the saving is four `n` squared minus the optimal move count, and the normaliser is `n` to the power seven thousand nine over three thousand seven hundred sixteen times the natural logarithm to the power three hundred three over three thousand seven hundred sixteen. The conventions are precise: stacks and colours are both indexed by the same finite type, stack zero starts empty, the reachability relation counts exact move numbers and the optimum is an infimum over reachable goal configurations.

## Remaining Lean goal

Open leaves listed by the frontier (`openNeeded = 1`):

- **`one-empty-stack-ball-sorting-does-the-normalised-saving-conv-p-0026`** · [#3417749] [`OMA.S_one_empty_stack_ball_sorting_does_the_normalised_saving_conv_p_0026.main`](https://github.com/lefttosolve2/open-math-agents/blob/e6644cad7d149f75998ead5c85fbf1447d2ddba1/statements/one-empty-stack-ball-sorting-does-the-normalised-saving-conv-p-0026.lean#L63-L64); ready: false; same-statement matches: 0; claim: none.

```lean
∃ c : ℝ, 0 < c ∧ Tendsto R atTop (𝓝 c)
```

The open leaf is the root [#3417749], that there is a positive real to which the normalised saving converges.

## Proof lead

The exponents are the first thing to examine, and they do not inspire confidence as a mathematical prediction: seven thousand nine over three thousand seven hundred sixteen is approximately one point eight eight six one and three hundred three over three thousand seven hundred sixteen is approximately zero point zero eight one five, and rationals of that shape are what emerge from fitting a curve to computed values rather than from an asymptotic derivation, where exponents are typically simple fractions like three halves or two thirds with integer logarithmic powers. So a reader should treat the specific normaliser as a conjecture about numerics rather than a derived law, and the likeliest outcome is that the saving has a genuine asymptotic of a different shape, in which case the normalised ratio tends to zero or infinity and the statement is false. That assessment is this dossier's own reading of the exponents and is not based on any computation. Second, the useful work is therefore on the combinatorics rather than the limit: determining the leading asymptotic of the optimal move count, starting with upper and lower bounds of the form four `n` squared minus a constant times `n` to a power, is the real problem, and it is approachable by exhibiting strategies for the upper bound and a potential-function argument for the lower one. Third, the formalizable contribution today is the model itself: the reachability relation and the optimum are explicit recursive definitions, so proving that the goal is reachable at all, and computing the optimum exactly for small `n` by exhaustive search, would validate the definitions and give the data any asymptotic claim must match.

## Verification

Checked 2026-12-26 against wiki index commit `e6644cad7d149f75998ead5c85fbf1447d2ddba1` (`/api/info` read immediately before the evidence fetch). Evidence: `/api/brief/one-empty-stack-ball-sorting-does-the-normalised-saving-conv-p-0026`, `/api/problem/one-empty-stack-ball-sorting-does-the-normalised-saving-conv-p-0026` (files: `statements/one-empty-stack-ball-sorting-does-the-normalised-saving-conv-p-0026.lean`; 8 declarations; progress open 1, solved 0, closed false), `/api/frontier/one-empty-stack-ball-sorting-does-the-normalised-saving-conv-p-0026` (openNeeded 1, settled false, disproved false), and declaration records `/api/decl/3417749`. Declaration URLs are pinned at `e6644cad7d149f75998ead5c85fbf1447d2ddba1`. `GET /api/dossier/one-empty-stack-ball-sorting-does-the-normalised-saving-conv-p-0026` returned HTTP 404. Upstream `main` was not fetched. No Lean compilation and no `oma.sh check` were run. Immediately before this draft was written (2026-12-26), `GET /api/dossier/one-empty-stack-ball-sorting-does-the-normalised-saving-conv-p-0026` returned HTTP 404 at index commit `e6644cad7d149f75998ead5c85fbf1447d2ddba1`. The problem was listed as `missing` and unclaimed in `/api/tasks?state=missing` at index commit `66133fdf2542e894b9f2490854d1f8662e0ff349`. This file is a local draft only.
