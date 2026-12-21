## Summary
Let t(N) be the least positive m that cannot start a strictly increasing list of denominators at most N whose reciprocals sum to one. The [solution of Erdős 294](https://github.com/lefttosolve2/open-math-agents/blob/7b6fb0b28edfefc2ee2b6315f2a2a1498effc9eb/proofs/Erdos294.erdos_294.lean) [#154293] bounds t(N) above by O(N/log N). For some fixed real K, N / ((log N)(log log N)³(log log log N)^K) is O(t(N)).

## Reduction tree
The proof assembly [#154286] follows [R1](https://github.com/lefttosolve2/open-math-agents/blob/7b6fb0b28edfefc2ee2b6315f2a2a1498effc9eb/reductions/Erdos294.erdos_294.R1.lean) [#930641]. The upper estimate [#930635] [#154282] uses the eventual bound 200N/log N. For the lower estimate, [#930636] represents fractions in [1/3,1] whose denominators divide the prescribed least common multiple, using distinct denominators in [N/16,N]. The scale lemma [#930637] supplies L ≥ 32 and a common denominator Q ≥ 4N valid at L and N.

## Open hypotheses
All six inputs are solved. In the representation argument [#930632] the low-frequency sum has real part at least one [#930630], while the remaining sum has norm strictly below one [#930631]. The latter reduction [#930628] combines the mass bounds [#930619] with far-frequency control [#930620].

## Useful lemmas
For m ≥ 3 in range, choose v+Q = um so v/Q and (Q−u)/Q lie in [1/3,1]. Represent the former at L, multiply its denominators by m, and represent the latter at N. Adding 1/m gives 1/m + v/(mQ) + (Q−u)/Q = 1. For m = 2 and N ≥ 6 use 1/2 + 1/3 + 1/6.

## Attempts and obstacles
The first scaled block starts above m since L ≥ 32, and 16mL < N separates it from the second. Without this check equal denominators could collide. Conversely a prime p with j = ⌊N/p⌋ and j lcm(1,…,j) < p obstructs a representation starting at p [#930641]. No failed attempts were listed and no independent Lean build was run.
