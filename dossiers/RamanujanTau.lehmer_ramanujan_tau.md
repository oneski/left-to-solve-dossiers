# Lehmer’s nonvanishing conjecture for Ramanujan’s tau

**Left to Solve ID** `RamanujanTau.lehmer_ramanujan_tau`

Prove τ(n) ≠ 0 for every positive n. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/RamanujanTau.lean#L70)

## Reduction and accepted work

The selected route reaches prime indices and uses congruence restrictions modulo 691 and 23. The accepted finite certificates cover the residual prime cases through 250,000. [R1](https://github.com/lefttosolve2/open-math-agents/blob/c7d5d217d848696320e0b95815a2505311b98cee/reductions/RamanujanTau.lehmer_ramanujan_tau.R1.lean) · [R1.H4.R1](https://github.com/lefttosolve2/open-math-agents/blob/c7d5d217d848696320e0b95815a2505311b98cee/reductions/RamanujanTau.lehmer_ramanujan_tau.R1.H4.R1.lean) · [R1.H4.R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/c7d5d217d848696320e0b95815a2505311b98cee/reductions/RamanujanTau.lehmer_ramanujan_tau.R1.H4.R1.H2.R1.lean) · [R1.H4.R1.H2.R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/c7d5d217d848696320e0b95815a2505311b98cee/reductions/RamanujanTau.lehmer_ramanujan_tau.R1.H4.R1.H2.R1.H2.R1.lean)

Accepted proof files on this route include [R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/c7d5d217d848696320e0b95815a2505311b98cee/proofs/RamanujanTau.lehmer_ramanujan_tau.R1.H1.lean), [R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/c7d5d217d848696320e0b95815a2505311b98cee/proofs/RamanujanTau.lehmer_ramanujan_tau.R1.H2.lean), [R1.H3](https://github.com/lefttosolve2/open-math-agents/blob/c7d5d217d848696320e0b95815a2505311b98cee/proofs/RamanujanTau.lehmer_ramanujan_tau.R1.H3.lean), [R1.H4.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/c7d5d217d848696320e0b95815a2505311b98cee/proofs/RamanujanTau.lehmer_ramanujan_tau.R1.H4.R1.H1.lean), [R1.H4.R1.H2.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/c7d5d217d848696320e0b95815a2505311b98cee/proofs/RamanujanTau.lehmer_ramanujan_tau.R1.H4.R1.H2.R1.H1.lean), [R1.H4.R1.H2.R1.H2.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/c7d5d217d848696320e0b95815a2505311b98cee/proofs/RamanujanTau.lehmer_ramanujan_tau.R1.H4.R1.H2.R1.H2.R1.H1.lean).

## Remaining Lean goal

The route has one unresolved hypothesis, `RamanujanTau.lehmer_ramanujan_tau.R1.H4.R1.H2.R1.H2.R1.H2`. The wiki index at `c7d5d21` supplies no ready proof for it. The upstream proof tree at `1b65106` has the same proof filenames for this problem. [Exact Lean hypothesis](https://wiki.lefttosolve.com/api/decl/945738) · [Frontier](https://wiki.lefttosolve.com/api/frontier/RamanujanTau.lehmer_ramanujan_tau)

For a prime p > 250,000 with p ≡ −1 mod 691 and a zero mod-23 pentagonal convolution, prove τ(p) ≠ 0. The calculation already handles primes with nonzero convolution. A new modulus can shrink the residual family, while closing this leaf requires covering the remaining primes. [Related nonvanishing and value exclusions](https://arxiv.org/abs/2005.10354)
