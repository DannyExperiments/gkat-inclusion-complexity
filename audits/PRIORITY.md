# Q3560 / #107 — GKAT guarded-language inclusion

**Assessment.** High confidence in the question match. Moderate confidence in novelty of the lower bound after a bounded primary-source search.

```text
vertices       v0  v1  v2  v3  ...  v_last  0 0
E checks       [----]  [----]       ends at second zero
F checks           [----]  [----]   ends at second zero iff a shifted edge fails
```

Rooduijn–Kozen–Silva, Proposition 2 and §7, give the nondeterministic logspace upper bound and explicitly ask about optimality. The proof stores syntax-tree pointers and atom annotations, which are constant-sized with the test alphabet fixed. The packet supplies the lower bound under deterministic logspace many-one reductions using one primitive test, one primitive action and ordinary syntax trees. The proof recognizes walks through two GKAT expressions that check alternating edges and distinguishes acceptance positions with two footer atoms. Thus it applies for each fixed test and action alphabet with at least one symbol of each kind. [Published chapter, Proposition 2 and §7](https://link.springer.com/chapter/10.1007/978-3-031-63501-4_14), [Author full version](https://arxiv.org/html/2405.07505v1)

The original Smolka et al. algorithm concerns equality, which has different closure and product questions. The lower bound for inclusion of unrestricted deterministic automata does not by itself transfer to structured GKAT syntax. Ten Cate–Kappé distinguish deterministic regular KAT languages from the GKAT expression class. Rot–Schmid–Wagemaker treat equivalence under hypotheses, with a different input language. Targeted searches by theorem phrase, conclusion wording, authors, and recent author publication lists did not show an earlier matching guarded-language inclusion lower bound. [Smolka et al.](https://doi.org/10.1145/3371129), [Ten Cate–Kappé](https://doi.org/10.1145/3704861), [Rot–Schmid–Wagemaker](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.CONCUR.2026.46)
