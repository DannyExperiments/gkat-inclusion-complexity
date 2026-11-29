# Q3560 independent proof review

**High confidence.** The source’s Proposition 2 gives the stated upper bound under its fixed alphabets. The new lower bound uses a single primitive test and action. [Rooduijn–Kozen–Silva, §§6–7](https://arxiv.org/html/2405.07505v1#S6)

The word diagram is

    [1 s] [1 v1] [1 v2] [1 v3] ... [1 t] 0 0
      E checks (0,1), (2,3), ...   F checks (1,2), (3,4), ...

Each bracket includes k index bits and comprises k+1 consumed positions. At a marker, the initial p arrives at the first data bit, and k conditional actions arrive precisely at the next boundary. Each pair-parser checks the second marker or branches only under its known value 1. E’s final-vertex test is at the post-pair boundary before the loop condition; marker 1 means another pair, and 0 means the terminal vertex must be t. The additional p followed by test 0 makes successful E executions consume precisely the footer with two zeros. It also prevents acceptance of trailing actions, by exact guarded-string trace semantics. Extra unused tests do not affect path selection. No action except p can appear in an E-word, and in the displayed form a 0 data bit does not trigger a loop exit because guards of the pair loops are tested only at boundaries.

For F restricted to E-words, one initial Skip places it at position 1. If every shifted edge is valid, an even number of total vertices leaves exactly one unpaired final block, after which the outer loop stops at the first zero. The literal guarded word contains one further action, so F’s proper successful prefix does not accept it. An invalid shifted edge sends F to the next block boundary or the first footer zero. Its inner loop consumes all remaining marked blocks, then the explicit p moves to the second zero; that zero forces the outer loop to terminate exactly at the final atom. Both conditions hold for the shortest even walk, with no shifted edge. The added t-loop handles s=t and either parity without introducing new reachability to t.

The trie paths and return states fit O(log n) bits because depth is 2k+O(1) and the inlined suffix is fixed structure of O(k) actions, while reading the input graph to check an edge only requires storing the two decoded vertices and counters. The output grows polynomially for ordinary explicit graph encodings; one can use an adjacency matrix as the canonical NL-complete input. There is no syntax-DAG dependency or use of general language complement inside an expression. A replay checked exact product reachability for all 4,674 tested instances. The proof claims inclusion in the fixed nonempty alphabet setting, with no conclusion for variable alphabets, zero-test or zero-action fragments, or other equivalence notions.
