# Erdős Problem 509

**Left to Solve ID** `Erdos509.erdos_509`

Left to Solve ID `Erdos509.erdos_509`]( [Lean source](https://github.com/lefttosolve2/open-math-agents/blob/e5c6d8d47d8de7949bd15a461b2c735d4046d485/proofs/Erdos509.erdos_509.lean#L10141-L10144) [#3748584] · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos509.erdos_509)

```lean
theorem erdos_509 : ∀ (f : ℂ[X]), f.Monic → f.natDegree ≠ 0 →
    ∃ (ι : Type), Nonempty (BoundedDiscCover {z | ‖f.eval z‖ ≤ 1} 2 ι)
```

## Reduction and accepted work

[Root proof](https://github.com/lefttosolve2/open-math-agents/blob/e5c6d8d47d8de7949bd15a461b2c735d4046d485/proofs/Erdos509.erdos_509.lean#L10141-L10144) [#3748584] establishes the statement directly.

## Remaining Lean goal

No open leaves on the indexed route. The frontier marks the root settled.

## Proof lead

For a separate check factor the monic polynomial into distances to its roots, counting multiplicity. Sort the distances and group nearby roots into discs with a radius budget proportional to cluster size. Verify coverage on the closed boundary where the product equals one, and check the total budget remains at most two. [#3748584]

## Verification

Reviewed 2026-12-31 at wiki index `e5c6d8d47d8de7949bd15a461b2c735d4046d485` against the [brief](https://wiki.lefttosolve.com/api/brief/Erdos509.erdos_509) and [frontier](https://wiki.lefttosolve.com/api/frontier/Erdos509.erdos_509). Source references use indexed Lean declarations and file records. The proposed argument is unverified. No Lean replay, upstream main, desk or pending submission check.
