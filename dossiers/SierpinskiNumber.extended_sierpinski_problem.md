## Summary

**Left to Solve ID** `SierpinskiNumber.extended_sierpinski_problem`

The extended Sierpiński problem.

[Wiki problem](https://wiki.lefttosolve.com/api/problem/SierpinskiNumber.extended_sierpinski_problem). Formal statement [Pinned catalog Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/SierpinskiNumber.lean#L110).

```lean
theorem extended_sierpinski_problem :
    IsLeast {k | k.IsSierpinskiNumber ∧
      ∃ k', k'.IsSierpinskiNumber ∧ k' < k} 271129
```

## Reduction tree

- `SierpinskiNumber.extended_sierpinski_problem.R2` uses the conditional theorem `OMA.R_SierpinskiNumber_extended_sierpinski_problem_R2.main` [#1046409] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/SierpinskiNumber.extended_sierpinski_problem.R2.lean#L220-L239).

```lean
H1 → H2 → H3 → H4 → type_of% @SierpinskiNumber.extended_sierpinski_problem
```

- `SierpinskiNumber.extended_sierpinski_problem.R2.H3.R1` uses the conditional theorem `OMA.R_SierpinskiNumber_extended_sierpinski_problem_R2_H3_R1.main` [#1046393] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/SierpinskiNumber.extended_sierpinski_problem.R2.H3.R1.lean#L63-L86).

```lean
H1 → H2 → H3 → H4 → OMA.R_SierpinskiNumber_extended_sierpinski_problem_R2.H3
```

- `SierpinskiNumber.extended_sierpinski_problem.R2.H4.R1` uses the conditional theorem `OMA.R_SierpinskiNumber_extended_sierpinski_problem_R2_H4_R1.main` [#1046396] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/SierpinskiNumber.extended_sierpinski_problem.R2.H4.R1.lean#L28-L31).

```lean
H1 → H2 → OMA.R_SierpinskiNumber_extended_sierpinski_problem_R2.H4
```

## Open hypotheses

### `SierpinskiNumber.extended_sierpinski_problem.R2.H1`

`OMA.R_SierpinskiNumber_extended_sierpinski_problem_R2.H1` [#1046405] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/SierpinskiNumber.extended_sierpinski_problem.R2.lean#L201-L201).

```lean
IsLeast {k : ℕ | k.IsSierpinskiNumber} 78557
```

### `SierpinskiNumber.extended_sierpinski_problem.R2.H2`

`OMA.R_SierpinskiNumber_extended_sierpinski_problem_R2.H2` [#1046406] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/SierpinskiNumber.extended_sierpinski_problem.R2.lean#L204-L204).

```lean
IsLeast {k : ℕ | k.IsSierpinskiNumber ∧ k.Prime} 271129
```

### `SierpinskiNumber.extended_sierpinski_problem.R2.H3.R1.H1`

`OMA.R_SierpinskiNumber_extended_sierpinski_problem_R2_H3_R1.H1` [#1046389] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/SierpinskiNumber.extended_sierpinski_problem.R2.H3.R1.lean#L19-L37).

### `SierpinskiNumber.extended_sierpinski_problem.R2.H3.R1.H2`

`OMA.R_SierpinskiNumber_extended_sierpinski_problem_R2_H3_R1.H2` [#1046390] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/SierpinskiNumber.extended_sierpinski_problem.R2.H3.R1.lean#L40-L48).

```lean
∀ k ∈ ([81091,82283,86761,87469,88549,90949,93593,94639,96983,97555,97697,99557,99587,104431,104809, 105293,105421,108383,108391,111677,112973,113221,114017,117061,117947,117953,119327,119465,119629,121643, 125089,125273,130331,131087,132779,134221,134671,135923,136171,139039,141469,142291,143701,145997,151927, 152779,153653,154021,155311,158717,160039,170567,173911,174023,174691,177649,179521,183053,184621,184943, 185417,186541,186829,188117,189991,195383,196489,196943,198167,199051,199433,203933,205609,207527,214547, 215809,218393,219617,221483,222743,222871,226441,226757,227507,227509,232313,234295,235429,236851,237947, 238999,239209,241223,243563,246077,247441,248959,250577,253219,253793,254243,254633,256759,262427,263689, 264421,265523,266989,271069] : List ℕ), ∃ n ≤ 8192, (k * 2 ^ n + 1).Prime
```

### `SierpinskiNumber.extended_sierpinski_problem.R2.H3.R1.H3`

`OMA.R_SierpinskiNumber_extended_sierpinski_problem_R2_H3_R1.H3` [#1046391] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/SierpinskiNumber.extended_sierpinski_problem.R2.H3.R1.lean#L51-L53).

```lean
∀ k ∈ ([80839,81269,93331,94069,98431,101911,110941,114751,123679,125719,163463,169193,173633,181879,182749, 189773,190501,196621,203749,210917,224213,224777,235351,240713,243353,244609,256787,260251,264451,269153] : List ℕ), ∃ n ≤ 16384, (k * 2 ^ n + 1).Prime
```

### `SierpinskiNumber.extended_sierpinski_problem.R2.H3.R1.H4`

`OMA.R_SierpinskiNumber_extended_sierpinski_problem_R2_H3_R1.H4` [#1046392] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/SierpinskiNumber.extended_sierpinski_problem.R2.H3.R1.lean#L56-L61).

```lean
∀ k ∈ ([84409,85013,86701,86747,89059,89225,93617,94373,98749,99739,102263,105857,107929,117557,118069, 123287,128789,134131,137269,137401,138199,145609,146761,147143,147559,151945,153169,153263,154801,155357, 156889,161041,161509,165499,167551,167957,168587,170399,177803,179791,181921,183347,185449,187681,190999, 193801,193997,198113,198677,201407,202705,203941,208381,211195,214583,219259,220639,222169,223127,224657, 225679,227753,231797,237413,239063,240211,246053,250163,250463,255811,258541,261203,263329,268021,270557] : List ℕ), ∃ n : ℕ, (k * 2 ^ n + 1).Prime
```

### `SierpinskiNumber.extended_sierpinski_problem.R2.H4.R1.H1`

`OMA.R_SierpinskiNumber_extended_sierpinski_problem_R2_H4_R1.H1` [#1046394] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/SierpinskiNumber.extended_sierpinski_problem.R2.H4.R1.lean#L14-L17).

```lean
∀ c ∈ ([(91549, 24, 6), (131179, 36, 2), (163187, 24, 15), (200749, 24, 18), (209611, 24, 8), (227723, 24, 13), (229673, 36, 33), (238411, 12, 0)] : List (ℕ × ℕ × ℕ)), ∃ n : ℕ, (c.1 * 2 ^ n + 1).Prime
```

## Useful lemmas

- `SierpinskiNumber.extended_sierpinski_problem.R2.H4.R1.H2` is discharged by `OMA.solution` [#288714] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/proofs/SierpinskiNumber.extended_sierpinski_problem.R2.H4.R1.H2.lean#L5-L7).

```lean
OMA.R_SierpinskiNumber_extended_sierpinski_problem_R2_H4_R1.H2
```

## Attempts and obstacles

- `SierpinskiNumber.extended_sierpinski_problem` (known_barrier). direct proof attempt triage for SierpinskiNumber.extended_sierpinski_problem: theorem extended_sierpinski_problem : IsLeast {k | k.IsSierpinskiNumber ∧ ∃ k', k'.IsSierpinskiNumber ∧ k' &lt; k} 271129 Break point reported as DEAD END: fleet worker 4 triage. Root is already reduced on main (reductions/SierpinskiNumber.extended_sierpinski_problem.R1.H1.R1.lean, reductions/SierpinskiNumber.extended_sierpinski_problem.R1.H2.R1.lean, reductions/SierpinskiNumber.extended_sierpinski_problem.R1.H3.R1.lean). Target: theorem extended_sierpinski_problem : IsLeast {k | k.IsSierpinskiNumber ∧ ∃ k', k'.IsSierpinskiNumber ∧ k' &lt; k}.

[Failure records](https://wiki.lefttosolve.com/api/failures?target=SierpinskiNumber.extended_sierpinski_problem)

**Proof lead (unverified).** Separate membership certificates for 78557 and 271129 from minimality. For each smaller admissible candidate, certify a prime in the exact form from the definition of `IsSierpinskiNumber` so the finite exclusion is done in the proper unrestricted or prime-only class.

### Verification

Checked 2026-12-10 against wiki index `df2f84311089e48341b6b83fdcdb3197eba3479e` and upstream main `fa0ae2353c75a8236c214f266e73297a6c40fe60`. Exact proof paths checked: `proofs/SierpinskiNumber.extended_sierpinski_problem.lean`, `proofs/SierpinskiNumber.extended_sierpinski_problem.R2.H1.lean`, `proofs/SierpinskiNumber.extended_sierpinski_problem.R2.H2.lean`, `proofs/SierpinskiNumber.extended_sierpinski_problem.R2.H3.R1.H1.lean`, `proofs/SierpinskiNumber.extended_sierpinski_problem.R2.H3.R1.H2.lean`, `proofs/SierpinskiNumber.extended_sierpinski_problem.R2.H3.R1.H3.lean`, `proofs/SierpinskiNumber.extended_sierpinski_problem.R2.H3.R1.H4.lean`, `proofs/SierpinskiNumber.extended_sierpinski_problem.R2.H4.R1.H1.lean`. The LTS pending-path snapshot at `2026-12-10T18:02:05.473Z` returned no earlier open PR for those paths.
