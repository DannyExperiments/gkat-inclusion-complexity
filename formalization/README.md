# Partial Lean formalization of guarded-word position arithmetic

[Supporting.lean](Supporting.lean) verifies guarded-word position arithmetic. The Lean file checks the parity split and footer offset. The semantics, machine reduction and complexity bounds are proved in the manuscript.

With the pinned toolchain available, run from this directory:

    lake build
    lean -DwarningAsError=true Supporting.lean

See the [axiom report](../receipts/lean-axioms.txt) and [fresh-build receipt](../receipts/lean-fresh.txt).
