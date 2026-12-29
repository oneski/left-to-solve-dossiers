# Exact value of the signed third autocorrelation constant

**Left to Solve ID** `signed-third-autocorrelation-constant`

Prove existence of the greatest signed autocorrelation constant and locate it strictly between the two specified decimal bounds. [#4108852]

[Pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/d031e83f3fd900061ddd34cdeb50833bcf9ab152/statements/signed-third-autocorrelation-constant.lean#L28-L35) · [Wiki](https://wiki.lefttosolve.com/problem/signed-third-autocorrelation-constant)

## Reduction and accepted work

The frontier still lists the statement [`main`](https://github.com/lefttosolve2/open-math-agents/blob/d031e83f3fd900061ddd34cdeb50833bcf9ab152/statements/signed-third-autocorrelation-constant.lean#L28-L35) [#4108852]. No reduction intervenes. A proof-file entry alone does not establish closure.

## Remaining Lean goal

- `signed-third-autocorrelation-constant` [`main`](https://github.com/lefttosolve2/open-math-agents/blob/d031e83f3fd900061ddd34cdeb50833bcf9ab152/statements/signed-third-autocorrelation-constant.lean#L28-L35) [#4108852]

> `∃ C : ℝ, IsGreatest {c : ℝ | ∀ f : ℝ → ℝ, Integrable f volume → SupportedOnQuarter f → ∀ M : ℝ, IsEssAbsBound (AutoConv f) M → c * (∫ x in Set.Icc (-(1 : ℝ) / 4) (1 / 4), f x) ^ 2 ≤ M} C ∧ 1.333333333441 < C ∧ C < 1.451300424491136` (indexed excerpt, see linked declaration for full context)


## Proof lead

Proposed approach (unverified). For nonzero integral normalize to unit mass and take the infimum of admissible essential bounds. Treat zero integral by nonnegativity. For the strict upper bound seek a signed step function with rational mesh, checking the piecewise affine convolution at all breakpoints. The strict lower bound needs a uniform inequality for signed inputs. [#4108852]

## Verification

2026-12-28 · Wiki index revision from the pinned declarations `d031e83f3fd900061ddd34cdeb50833bcf9ab152`. Compared the [brief](https://wiki.lefttosolve.com/api/brief/signed-third-autocorrelation-constant) and [frontier](https://wiki.lefttosolve.com/api/frontier/signed-third-autocorrelation-constant). Proof paths follow the index layout. No independent source checkout or Lean replay.
