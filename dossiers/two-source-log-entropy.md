# Two-source extractors for logarithmic min-entropy

**Left to Solve ID** `two-source-log-entropy`

Is there a constant `C` and an explicit polynomial-time function `E_n : {0,1}ⁿ × {0,1}ⁿ → {0,1}` such that, for any two independent `n`-bit sources `X, Y` with min-entropy at least `log₂ n + C`, the probability `Pr[E(X, Y) = 1]` is within `1/100` of `1/2`? The Lean root asserts that one exists, with min-entropy expressed as point probabilities at most `1/(n·2^C)`.
[Wiki problem](https://wiki.lefttosolve.com/problem/two-source-log-entropy) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/7fb0f6d227202f1c09580199866a508570c2cd4b/statements/two-source-log-entropy.lean)

## Reduction and accepted work

There is no reduction file and no proof file. The root `OMA.S_two_source_log_entropy.main` [#3426059] is open, with three definitions: `PolyTime`, `induced` and `IsLaw`.

## Remaining Lean goal

The open leaf is `two-source-log-entropy`, declaration [#3426059]:

```lean
∃ (C : ℕ) (E : (n : ℕ) → (Fin n → Bool) → (Fin n → Bool) → Bool),
  PolyTime (induced E) ∧ ∀ n : ℕ, 1 ≤ n → ∀ X Y : (Fin n → Bool) → ℝ, IsLaw X → IsLaw Y →
    (∀ x, X x ≤ 1 / ((n : ℝ) * 2 ^ C)) → (∀ y, Y y ≤ 1 / ((n : ℝ) * 2 ^ C)) →
      |(∑ x, ∑ y, if E n x y then X x * Y y else 0) - 1 / 2| ≤ 1 / 100
```

The bound has to hold for every `n ≥ 1`, including small `n`, where `n·2^C > 2ⁿ` makes the hypothesis unsatisfiable. That is harmless because the claim is then vacuous.

## Proof lead

As recalled here without a check, explicit two-source extractors went from linear entropy (Bourgain, Raz) to polylogarithmic entropy (Chattopadhyay–Zuckerman) and then to `O(log n)` entropy for constant error (X. Li). Reaching `log n + O(1)` is the remaining gap, and it matches the non-explicit optimum. Two routes: improve the additive constant in Li's construction, or find an explicit Ramsey-graph-style construction at this entropy. Both are research problems. A Lean proof would also need `PolyTime` for a complex construction, so the first formal milestone would be the non-explicit existence (probabilistic method) with `PolyTime` dropped. That is a separate statement and is unverified as a target.

## Verification

Checked 2026-12-24 against wiki index commit `7fb0f6d227202f1c09580199866a508570c2cd4b` (nearest `/api/info` snapshot, built 2026-12-25T02:44:12.340Z). Evidence: `/api/brief/two-source-log-entropy`, `/api/problem/two-source-log-entropy` (files: `statements/two-source-log-entropy.lean`; 4 declarations; progress open 1, solved 0, closed false), `/api/frontier/two-source-log-entropy` (openNeeded 1, settled false, disproved false), and declaration records `/api/decl/3426059`. Declaration URLs are pinned at `7fb0f6d227202f1c09580199866a508570c2cd4b`. `GET /api/dossier/two-source-log-entropy` returned HTTP 404. Upstream `main` was not fetched. No Lean compilation and no `oma.sh check` were run. This file is a local draft only.
