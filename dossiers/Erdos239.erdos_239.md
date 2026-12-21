## Summary
[Erdős 239](https://www.erdosproblems.com/239) asks whether the means (f(1)+⋯+f(N))/N converge for a real sign-valued multiplicative function. The [accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/cb2942d5740e87773c52e473760056bed58a3350/proofs/Erdos239.erdos_239.lean) [#2958567] assumes f(1) = 1, signs on positive integers and multiplicativity for coprime pairs. Values at higher prime powers need not be powers of f(p).

## Reduction tree
[R1](https://github.com/lefttosolve2/open-math-agents/blob/cb2942d5740e87773c52e473760056bed58a3350/reductions/Erdos239.erdos_239.R1.lean) [#929380] splits on summability of (1−f(p))/p over primes. Only negative signs contribute, each giving 2/p. Convergence gives a divisor expansion f(n) = Σ_{d|n} g(d) with Σ|g(d)|/d finite [#929377]. Divergence leads to mean zero [#929378] after ruling out every real frequency using [#929379].

## Open hypotheses
None. The mean-zero subreduction [#929375] first finds a single finite set of primes whose twisted sum exceeds B simultaneously for all t in [−T,T] [#929373]. The uniform estimate is then the input to [#929374].

## Useful lemmas
The divisor averaging step needs only the summability and expansion from [#929377]. Each positive d contributes g(d)⌊N/d⌋/N. The bound |g(d)|/d controls the tail uniformly, so the mean tends to Σ_{d≥1}g(d)/d.

## Attempts and obstacles
In the divergent case t = 0 gives exactly the original series. For t ≠ 0 set x = f(p)cos(t log p). Then 1−cos(2t log p) = 2(1−x²) ≤ 4(1−x). Summability of (1−x)/p would contradict [#929379] at the nonzero frequency 2t. This use of f(p)² = 1 explains why the sign hypothesis matters even though the mean-zero lemma allows bounded inputs. No failed attempts were returned and no independent Lean build was run.
