# Ben Green's Open Problem 14 — W 3 15

**Left to Solve ID** `Green14.W_3_15`

Determine the indicated asymmetric van der Waerden number for progressions of lengths three and fifteen. The remaining route excludes Boolean colorings of 218 positions in four specified central-color branches. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/GreensOpenProblems/14.lean#L214) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Green14.W_3_15)

## Reduction and accepted work

The selected conditional route is [Green14.W_3_15.R2](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/reductions/Green14.W_3_15.R2.lean) → [Green14.W_3_15.R2.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/reductions/Green14.W_3_15.R2.H2.R1.lean). Each reduction discharges its parent only after its hypotheses are proved; the open inputs are listed below.

Accepted sibling [Green14.W_3_15.R2.H1](https://github.com/lefttosolve2/open-math-agents/blob/17b53fc6e6af43569512a7bbb03f2e8452a7e810/proofs/Green14.W_3_15.R2.H1.lean) supplies the `H1` input to `Green14.W_3_15.R2`. Its path is present in the pinned proof tree; its full hypothesis is in the linked source.

## Remaining Lean goal

- **`Green14.W_3_15.R2.H2.R1.H1`** — [declaration 927891](https://wiki.lefttosolve.com/api/decl/927891); [pinned file](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/reductions/Green14.W_3_15.R2.H2.R1.lean).

```lean
∀ c : ℕ → Bool, c 102 = true → (∀ a d : ℕ, 0 < d → a + 2 * d < 218 → ¬ ∀ t ≤ 2, c (a + t * d) = true) → (∀ a d : ℕ, 0 < d → a + 14 * d < 218 → ¬ ∀ t ≤ 14, c (a + t * d) = false) → (∀ n o : ℕ, n = 201 ∨ n = 206 → o + n ≤ 218 → (∃ a d : ℕ, 0 < d ∧ a + 2 * d < n ∧ ∀ t ≤ 2, c (o + (a + t * d)) = true ∨ c (o + (n - 1 - (a + t * d))) = true) ∧ (∃ a d : ℕ, 0 < d ∧ a + 14 * d < n ∧ ∀ t ≤ 14, c (o + (a + t * d)) = false ∨ c (o + (n - 1 - (a + t * d))) = false)) → False
```

- **`Green14.W_3_15.R2.H2.R1.H2`** — [declaration 927892](https://wiki.lefttosolve.com/api/decl/927892); [pinned file](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/reductions/Green14.W_3_15.R2.H2.R1.lean).

```lean
∀ (c : ℕ → Bool) (i : ℕ), 103 ≤ i → i ≤ 104 → c i = true → (∀ j, 102 ≤ j → j < i → c j = false) → (∀ a d : ℕ, 0 < d → a + 2 * d < 218 → ¬ ∀ t ≤ 2, c (a + t * d) = true) → (∀ a d : ℕ, 0 < d → a + 14 * d < 218 → ¬ ∀ t ≤ 14, c (a + t * d) = false) → (∀ n o : ℕ, n = 201 ∨ n = 206 → o + n ≤ 218 → (∃ a d : ℕ, 0 < d ∧ a + 2 * d < n ∧ ∀ t ≤ 2, c (o + (a + t * d)) = true ∨ c (o + (n - 1 - (a + t * d))) = true) ∧ (∃ a d : ℕ, 0 < d ∧ a + 14 * d < n ∧ ∀ t ≤ 14, c (o + (a + t * d)) = false ∨ c (o + (n - 1 - (a + t * d))) = false)) → False
```

- **`Green14.W_3_15.R2.H2.R1.H3`** — [declaration 927893](https://wiki.lefttosolve.com/api/decl/927893); [pinned file](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/reductions/Green14.W_3_15.R2.H2.R1.lean).

```lean
∀ (c : ℕ → Bool) (i : ℕ), 105 ≤ i → i ≤ 107 → c i = true → (∀ j, 102 ≤ j → j < i → c j = false) → (∀ a d : ℕ, 0 < d → a + 2 * d < 218 → ¬ ∀ t ≤ 2, c (a + t * d) = true) → (∀ a d : ℕ, 0 < d → a + 14 * d < 218 → ¬ ∀ t ≤ 14, c (a + t * d) = false) → (∀ n o : ℕ, n = 201 ∨ n = 206 → o + n ≤ 218 → (∃ a d : ℕ, 0 < d ∧ a + 2 * d < n ∧ ∀ t ≤ 2, c (o + (a + t * d)) = true ∨ c (o + (n - 1 - (a + t * d))) = true) ∧ (∃ a d : ℕ, 0 < d ∧ a + 14 * d < n ∧ ∀ t ≤ 14, c (o + (a + t * d)) = false ∨ c (o + (n - 1 - (a + t * d))) = false)) → False
```

- **`Green14.W_3_15.R2.H2.R1.H4`** — [declaration 927894](https://wiki.lefttosolve.com/api/decl/927894); [pinned file](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/reductions/Green14.W_3_15.R2.H2.R1.lean).

```lean
∀ (c : ℕ → Bool) (i : ℕ), 108 ≤ i → i ≤ 116 → c i = true → (∀ j, 102 ≤ j → j < i → c j = false) → (∀ a d : ℕ, 0 < d → a + 2 * d < 218 → ¬ ∀ t ≤ 2, c (a + t * d) = true) → (∀ a d : ℕ, 0 < d → a + 14 * d < 218 → ¬ ∀ t ≤ 14, c (a + t * d) = false) → (∀ n o : ℕ, n = 201 ∨ n = 206 → o + n ≤ 218 → (∃ a d : ℕ, 0 < d ∧ a + 2 * d < n ∧ ∀ t ≤ 2, c (o + (a + t * d)) = true ∨ c (o + (n - 1 - (a + t * d))) = true) ∧ (∃ a d : ℕ, 0 < d ∧ a + 14 * d < n ∧ ∀ t ≤ 14, c (o + (a + t * d)) = false ∨ c (o + (n - 1 - (a + t * d))) = false)) → False
```

## Proof lead

Encode the 218 Boolean colors and every forbidden length-three and length-fifteen progression as clauses. Include the translated reflected-window assumptions and the indicated first-true-color interval in each branch. Produce a checked unsatisfiability certificate for each exact leaf. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `11f4e7370d10c88084285a0edf6fa6345e013807`. The problem and dossier endpoints were checked using the shared rate-limited scratch helper; the wiki reported no existing dossier. The complete pinned upstream proof tree at `17b53fc6e6af43569512a7bbb03f2e8452a7e810` has no file at `proofs/Green14.W_3_15.lean`, `proofs/Green14.W_3_15.R2.H2.R1.H1.lean`, `proofs/Green14.W_3_15.R2.H2.R1.H2.lean`, `proofs/Green14.W_3_15.R2.H2.R1.H3.lean`, `proofs/Green14.W_3_15.R2.H2.R1.H4.lean`. This is declaration and proof-path verification, not a Lean build. No computation was performed for this dossier; proposed ranges and certificates above are future work. Pending submissions and desk availability were not checked.
