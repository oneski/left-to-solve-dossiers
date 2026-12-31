# The extended Sierpiński problem.

**Left to Solve ID** `SierpinskiNumber.extended_sierpinski_problem`

Determine the least multipliers in the specified Sierpiński families with k·2^n+1 composite for every allowed exponent. [Lean reduction referencing the root](https://github.com/lefttosolve2/open-math-agents/blob/d8814bb31c2cae743ba6c8ef017815908d8094db/reductions/SierpinskiNumber.extended_sierpinski_problem.R2.lean#L220-L239) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/SierpinskiNumber.extended_sierpinski_problem)

## Reduction and accepted work

- [`SierpinskiNumber.extended_sierpinski_problem.R2`](https://github.com/lefttosolve2/open-math-agents/blob/d8814bb31c2cae743ba6c8ef017815908d8094db/reductions/SierpinskiNumber.extended_sierpinski_problem.R2.lean#L220-L239) [#980945] takes `H1 → H2 → H3 → H4` to `SierpinskiNumber.extended_sierpinski_problem`.
- [`SierpinskiNumber.extended_sierpinski_problem.R2.H3.R1`](https://github.com/lefttosolve2/open-math-agents/blob/d8814bb31c2cae743ba6c8ef017815908d8094db/reductions/SierpinskiNumber.extended_sierpinski_problem.R2.H3.R1.lean#L63-L86) [#2100495] takes `H1 → H2 → H3 → H4` to `SierpinskiNumber.extended_sierpinski_problem.R2.H3`.
- [`SierpinskiNumber.extended_sierpinski_problem.R2.H3.R1.H4.R1`](https://github.com/lefttosolve2/open-math-agents/blob/d8814bb31c2cae743ba6c8ef017815908d8094db/reductions/SierpinskiNumber.extended_sierpinski_problem.R2.H3.R1.H4.R1.lean#L23-L27) [#3913949] takes `H1 → H2` to `SierpinskiNumber.extended_sierpinski_problem.R2.H3.R1.H4`.
- [`SierpinskiNumber.extended_sierpinski_problem.R2.H4.R1`](https://github.com/lefttosolve2/open-math-agents/blob/d8814bb31c2cae743ba6c8ef017815908d8094db/reductions/SierpinskiNumber.extended_sierpinski_problem.R2.H4.R1.lean#L28-L31) [#980932] takes `H1 → H2` to `SierpinskiNumber.extended_sierpinski_problem.R2.H4`.

Solved inputs on this route

- [`SierpinskiNumber.extended_sierpinski_problem.R2.H3.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/d8814bb31c2cae743ba6c8ef017815908d8094db/proofs/SierpinskiNumber.extended_sierpinski_problem.R2.H3.R1.H1.lean) [#2100491] supplies Bulk table: every other odd composite coefficient in the gap has a prime with exponent at most 2048.
- [`SierpinskiNumber.extended_sierpinski_problem.R2.H3.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/d8814bb31c2cae743ba6c8ef017815908d8094db/proofs/SierpinskiNumber.extended_sierpinski_problem.R2.H3.R1.H2.lean) [#2100492] supplies Middle tier: these coefficients have a prime with exponent at most 8192.
- [`SierpinskiNumber.extended_sierpinski_problem.R2.H3.R1.H3`](https://github.com/lefttosolve2/open-math-agents/blob/d8814bb31c2cae743ba6c8ef017815908d8094db/proofs/SierpinskiNumber.extended_sierpinski_problem.R2.H3.R1.H3.lean) [#2100493] supplies Upper tier: these coefficients have a prime with exponent at most 16384.
- [`SierpinskiNumber.extended_sierpinski_problem.R2.H4.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/d8814bb31c2cae743ba6c8ef017815908d8094db/proofs/SierpinskiNumber.extended_sierpinski_problem.R2.H4.R1.H2.lean) [#980931] supplies Upstream-proved bridge from prime existence to the base-three square chain.

## Remaining Lean goal

[`SierpinskiNumber.extended_sierpinski_problem.R2.H1`](https://github.com/lefttosolve2/open-math-agents/blob/d8814bb31c2cae743ba6c8ef017815908d8094db/reductions/SierpinskiNumber.extended_sierpinski_problem.R2.lean#L201-L201) [#980941] · [Declaration](https://wiki.lefttosolve.com/api/decl/980941)

```lean
IsLeast {k : ℕ | k.IsSierpinskiNumber} 78557
```

[`SierpinskiNumber.extended_sierpinski_problem.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/d8814bb31c2cae743ba6c8ef017815908d8094db/reductions/SierpinskiNumber.extended_sierpinski_problem.R2.lean#L204-L204) [#980942] · [Declaration](https://wiki.lefttosolve.com/api/decl/980942)

```lean
IsLeast {k : ℕ | k.IsSierpinskiNumber ∧ k.Prime} 271129
```

[`SierpinskiNumber.extended_sierpinski_problem.R2.H3.R1.H4.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/d8814bb31c2cae743ba6c8ef017815908d8094db/reductions/SierpinskiNumber.extended_sierpinski_problem.R2.H3.R1.H4.R1.lean#L9-L14) [#3913947] · [Declaration](https://wiki.lefttosolve.com/api/decl/3913947)

Statement excerpt `∀ k ∈ ([84409,85013,86701,86747,89059,89225,93617,94373,98749,99739,102263,105857,107929,117557,118069, … 225679,227753,231797,237413,239063,240211,246053,250163,250463,255811,258541,261203,263329,268021,270557] : List ℕ), k ≤ 168587 → ∃ n : ℕ, (k * 2 ^ n + 1).Prime`

[`SierpinskiNumber.extended_sierpinski_problem.R2.H3.R1.H4.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/d8814bb31c2cae743ba6c8ef017815908d8094db/reductions/SierpinskiNumber.extended_sierpinski_problem.R2.H3.R1.H4.R1.lean#L16-L21) [#3913948] · [Declaration](https://wiki.lefttosolve.com/api/decl/3913948)

Statement excerpt `∀ k ∈ ([84409,85013,86701,86747,89059,89225,93617,94373,98749,99739,102263,105857,107929,117557,118069, … 225679,227753,231797,237413,239063,240211,246053,250163,250463,255811,258541,261203,263329,268021,270557] : List ℕ), 168587 < k → ∃ n : ℕ, (k * 2 ^ n + 1).Prime`

[`SierpinskiNumber.extended_sierpinski_problem.R2.H4.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/d8814bb31c2cae743ba6c8ef017815908d8094db/reductions/SierpinskiNumber.extended_sierpinski_problem.R2.H4.R1.lean#L14-L17) [#980930] · [Declaration](https://wiki.lefttosolve.com/api/decl/980930)

```lean
∀ c ∈ ([(91549, 24, 6), (131179, 36, 2), (163187, 24, 15), (200749, 24, 18), (209611, 24, 8), (227723, 24, 13), (229673, 36, 33), (238411, 12, 0)] : List (ℕ × ℕ × ℕ)), ∃ n : ℕ, (c.1 * 2 ^ n + 1).Prime
```

## Proof lead

Separate membership at 78557 from minimality. For membership, give a covering of exponent classes with a fixed divisor of 78557·2^n+1 on each class and prove properness. For smaller admissible multipliers the negated universal condition requires an actual prime witness for each surviving k, beyond any finite composite search.

## Verification

Checked 2026-12-31 at wiki index `d8814bb31c2cae743ba6c8ef017815908d8094db` against the [brief](https://wiki.lefttosolve.com/api/brief/SierpinskiNumber.extended_sierpinski_problem), [frontier](https://wiki.lefttosolve.com/api/frontier/SierpinskiNumber.extended_sierpinski_problem) and indexed declarations and file paths. The lead is unverified. No Lean replay, independent main-branch check, pending submission search or desk check was performed.
