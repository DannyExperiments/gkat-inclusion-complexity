# Q3560: GKAT guarded-language inclusion is NL-complete

**Exact source.** Rooduijn, Kozen and Silva, *A Cyclic Proof System for Guarded Kleene Algebra with Tests*, IJCAR 2024, [version of record, §7, p. 273](https://link.springer.com/chapter/10.1007/978-3-031-63501-4_14), asks about “the exact complexity of the language inclusion problem for GKAT-expressions.” [Author full version v1, §7, PDF p. 17](https://arxiv.org/pdf/2405.07505v1#page=17) repeats the question. Their nondeterministic logarithmic-space upper bound applies to syntax trees with the finite test alphabet fixed. We prove the matching deterministic logspace many-one lower bound for every fixed nonempty test and action alphabet.

Pick one primitive test b and one primitive action p. In a guarded word using only p, write the successive b-values as a bit string. Executing p advances one bit position; a test reads the current bit without advancing. Guarded conditionals read that bit and choose exactly one branch; while is the ordinary pretest loop. A word is accepted iff execution terminates successfully at its final atom having consumed exactly its actions. In particular, consuming a proper prefix is not acceptance of the whole word. These facts follow by induction from the guarded-string semantics with fusion. Extra tests are ignored.

## Reduction from directed nonreachability

Input is a directed graph on vertices numbered 0 through n−1 and designated s,t, with n≥1. Add the edge (t,t); this leaves reachability unchanged and allows padding the number of vertices of a walk to any sufficiently large even number. Write k=max(1,ceil(log₂ n)). Encode a vertex by a block of k+1 bits: marker 1 followed by the k-bit binary index. A candidate guarded word is a sequence of at least two, and an even number of, vertex blocks followed by bits 00. All actions between successive bits are p. The first footer zero is at a block boundary; the second is the final atom.

The expression Skip is p repeated k+1 times, written as ordinary composition. On a vertex block it moves from its marker to the next boundary. For a given vertex u, on a boundary with marker 1, consuming its index uses p for the marker and k nested b-conditionals, each consuming one data bit with p. More formally a binary trie of depth k has at an internal node the expression if b then (p; right) else (p; left), with the chosen GKAT continuation at each leaf; the marker is consumed by prepending p. A trie with this prefix parses a block known to have marker 1. Invalid encodings at leaves can be rejected with test false wherever appropriate.

Construct E as follows.
1. Check marker 1, then parse the first pair of blocks. Reject unless both encode vertices u,v, u=s, and (u,v) is an edge. In a pair parser, after consuming the first block, check marker 1 before consuming the second. At the leaf after the second block, require v=t if the current bit is 0, and do nothing if it is 1. Both are GKAT tests or constants at that leaf.
2. While b, parse another pair with the same rules except the u=s requirement.
3. Execute p and test ¬b.

The first loop exit is at the first footer zero, and step 3 accounts for the second. Thus E admits exactly the candidate words in which the first vertex is s, the last is t, all codes are legal, and the edges numbered by left vertex positions 0,2,4,… are present. This description also holds for zero extra pairs.

Construct F as follows.
1. Execute Skip once.
2. While b, parse the first vertex u of a pair. If its successor boundary has bit 0, do nothing further in the body. Otherwise parse the next block v. If (u,v) is an edge, do nothing further in the body. If it is not, execute the following fixed suffix in that branch: (while b do Skip); p.
3. Terminate successfully.

Both expressions use only GKAT operations. In particular F uses no break, mutable state, action-valued test, continuation variable, shared subroutine, or general complement. The inner while in the invalid-edge branch starts at a block boundary. On an E-word it skips all remaining blocks, reaches the first footer zero, then executes one p to the second zero. At that second zero the outer loop guard is false, so F accepts the whole E-word. If no shifted edge was invalid, F checks precisely edges at positions 1,3,5,… for which a next vertex exists. It consumes the final unpaired block and terminates at the first footer zero, hence rejects the E-word as a whole. A successful proper-prefix trace for F is harmless.

It follows that L(E) \ L(F) is exactly the encodings of even-vertex directed s–t walks in the augmented graph, with arbitrary values of unused tests. Such a walk exists iff t was reachable from s in the original graph: if s=t use the added loop, and otherwise pad by it only when needed; conversely drop the added loops from any witness. Thus directed nonreachability reduces to inclusion.

## Size and uniformity

E contains two pair-parser trees, one for the first pair and one as the body of the outer loop. F has one pair-parser tree, with at most 2^(2k) leaves. The skip-rest suffix is inlined separately in each invalid-edge leaf and has O(k) syntax size. A parse tree contains O(4^k) nodes before these suffixes, so each expression has O(n² log(n+1)) size; no syntax DAG is needed. A deterministic logspace transducer emits the trees with a depth-first traversal, keeping a path of at most 2k bits and O(log n) counters. This records the current prefix, parser phase, and branch-return steps; edge checks scan the input using the two decoded indices. It writes test and p symbols from the fixed alphabet. The standard directed nonreachability problem is NL-complete by NL=coNL. With the cited NL upper bound this proves NL-completeness.

## Source and overlap audit (2026-11-29)

- The final Springer chapter retains the question and gives the NL upper bound; arXiv:2405.07505 has one listed revision. The final chapter's fixed-alphabet syntax matches the reduction.
- [Smolka et al., POPL 2020](https://doi.org/10.1145/3371129) give a fast algorithm for equality, not the inclusion lower bound; their expressive automata are not interchangeable with syntax trees. Ordinary DFA product reachability does not prove the reduction here without showing both expressions have structured syntax.
- [ten Cate–Kappé, POPL 2025](https://doi.org/10.1145/3704861) distinguish deterministic KAT languages from GKAT; their intersection/control-flow results do not provide this lower bound. [Rot–Schmid–Wagemaker, CONCUR 2026](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.CONCUR.2026.46) concern equivalence under Hoare hypotheses and allow additional word hypotheses, absent here. [Weighted GKAT, ICALP 2025](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ICALP.2025.172) treats weighted bisimilarity, not exact language inclusion here.
- Exact-title, author, citation and keyword searches for inclusion hardness, NL-completeness, fixed alphabets and syntax-tree reductions did not locate an earlier matching result. No claim of exhaustive priority.
