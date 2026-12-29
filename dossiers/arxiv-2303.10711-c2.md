# Typicality without unary symbols

**Left to Solve ID** `arxiv-2303.10711-c2`

Show failure of the zero-one law in finite relational signatures with a higher-arity symbol and no unary symbol. [#4128597]

[Pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/3e46e788e37ec2f1dc97639d9641e4924cf388c8/statements/arxiv-2303.10711-c2.lean#L54-L56) · [Wiki problem](https://wiki.lefttosolve.com/problem/arxiv-2303.10711-c2)

## Reduction and accepted work

The index records [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/3e46e788e37ec2f1dc97639d9641e4924cf388c8/proofs/arxiv-2303.10711-c2.lean#L78-L95) [#4120714] as proved. Its exact target is

> `type_of% @OMA.S_arxiv_2303_10711_c2.main`


## Remaining Lean goal

The frontier marks `arxiv-2303.10711-c2` settled. No open leaf remains. The indexed target [`OMA.S_arxiv_2303_10711_c2.main`](https://github.com/lefttosolve2/open-math-agents/blob/3e46e788e37ec2f1dc97639d9641e4924cf388c8/statements/arxiv-2303.10711-c2.lean#L54-L56) [#4128597] reads

> `∀ L : FirstOrder.Language.{0, 0}, L.IsRelational → Finite (Σ r, L.Relations r) → IsEmpty (L.Relations 1) → (∃ r, 2 ≤ r ∧ Nonempty (L.Relations r)) → ¬ ZeroOneLaw L`

## Proof lead

Suggested proof audit (unverified). Evaluate a chosen relation on the constant tuple at each point. Complementing its interpretation swaps strict majorities and is involutive. Restrict to odd sizes to eliminate ties and contradict either proposed limit. [#4128597]

## Verification

2026-12-28 · Wiki index `3e46e788e37ec2f1dc97639d9641e4924cf388c8`. Compared the [brief](https://wiki.lefttosolve.com/api/brief/arxiv-2303.10711-c2) and [frontier](https://wiki.lefttosolve.com/api/frontier/arxiv-2303.10711-c2). Evidence is limited to indexed declarations. Binder excerpts ending mid-expression continue in the pinned source. No independent Lean replay.
