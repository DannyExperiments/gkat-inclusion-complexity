import Lean
namespace GuardedPositions

theorem even_or_shifted_pair {m i : Nat} (isEdge : i+1 < 2*m) :
    (∃ j : Nat, i = 2*j ∧ j < m) ∨
    (∃ j : Nat, i = 2*j+1 ∧ j+1 < m) := by
  have residue := Nat.mod_add_div i 2
  have range := Nat.mod_lt i (by decide : 0 < 2)
  by_cases h : i % 2 = 0
  · exact Or.inl ⟨i/2, by omega, by omega⟩
  · exact Or.inr ⟨i/2, by omega, by omega⟩

def boundary (width index : Nat) : Nat := index * width

theorem advance_pair (width index : Nat) :
    boundary width index + width + width = boundary width (index+2) := by
  unfold boundary
  rw [Nat.add_mul, Nat.two_mul]
  exact Nat.add_assoc _ _ _

theorem last_block_and_footer (width pairs : Nat) (nonzero : 0 < pairs) :
    boundary width (2*pairs - 1) + width = boundary width (2*pairs) ∧
    boundary width (2*pairs - 1) + width < boundary width (2*pairs) + 1 := by
  have idx : 2*pairs = (2*pairs - 1) + 1 := by omega
  have advance : boundary width (2*pairs - 1) + width = boundary width (2*pairs) := by
    rw [show boundary width (2*pairs) = boundary width ((2*pairs - 1) + 1) from congrArg (boundary width) idx]
    simp [boundary, Nat.add_mul]
  exact ⟨advance, by rw [advance]; omega⟩

end GuardedPositions
#print axioms GuardedPositions.even_or_shifted_pair
#print axioms GuardedPositions.advance_pair
#print axioms GuardedPositions.last_block_and_footer
