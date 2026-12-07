# Erdős Problem 724

**Left to Solve ID** `Erdos724.erdos_724`

Let $f(n)$ be the maximum number of mutually orthogonal Latin squares of order $n$. Is it true that $$f(n) \gg n^{1/2}?$$ This question is from [Er81]. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/724.lean#L69) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos724.erdos_724)

## Reduction and accepted work

Follow the conditional route below from the root; a reduction proves the root only after its hypotheses are supplied. The accepted sibling `Erdos724.erdos_724.R1.H1` supplies Proving by pigeonhole that pairwise orthogonal Latin squares of order `n ≥ 2` are
automatically distinct and squaring `(1 / C) * √n ≤ maxMOLS n` eliminates `LatinSquare`,
`IsOrthogonal`, `maxMOLS`, `sSup`, `Real.sqrt`, and `ℝ`, reducing Erdős Problem 724 to
pure-`ℕ` `t`-tuples of pairwise orthogonal Latin matrices with `n ≤ C ^ 2 * t ^ 2`. [R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos724.erdos_724.R1.lean)

Accepted proof files on this route include [R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Erdos724.erdos_724.R1.H1.lean).

## Remaining Lean goal

- `Erdos724.erdos_724.R1.H2` · [Lean declaration 920084](https://wiki.lefttosolve.com/api/decl/920084). There exist `C ≥ 1` and `N₀` such that every `n ≥ N₀` admits `t` pairwise orthogonal Latin matrices on `Fin n` with `n ≤ C ^ 2 * t ^ 2`.

```lean
∃ C N₀ : ℕ, 1 ≤ C ∧ ∀ n : ℕ, N₀ ≤ n → ∃ t : ℕ, n ≤ C ^ 2 * t ^ 2 ∧ ∃ L : Fin t → Fin n → Fin n → Fin n, (∀ a i, Function.Injective (fun j => L a i j)) ∧ (∀ a j, Function.Injective (fun i => L a i j)) ∧ ∀ a b : Fin t, a ≠ b → Function.Injective (fun p : Fin n × Fin n => (L a p.1 p.2, L b p.1 p.2))
```

## Proof lead

Construct at least sqrt(n)/C mutually orthogonal Latin squares for every sufficiently large n. Finite-field constructions handle prime powers; the missing bridge is a uniform all-orders construction with the stated square-root scale. A weaker power-law lower bound cannot satisfy n<=C^2*t^2. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/Erdos724.erdos_724.lean`, `proofs/Erdos724.erdos_724.R1.H2.lean`. The checks cover the indexed declarations and exact proof paths; full Lean sources were not independently compiled. No computation or proof lead here was Lean checked. Desk availability and pending submissions were not checked. [Frontier](https://wiki.lefttosolve.com/api/frontier/Erdos724.erdos_724)
