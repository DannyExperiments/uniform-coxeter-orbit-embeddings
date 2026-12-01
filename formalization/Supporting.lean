import Lean

set_option autoImplicit false

namespace CoxeterOrbit

/-- A negative neighboring coordinate becomes positive and grows when fired across. -/
theorem restoresNeighbor (C a magnitude : Int) (h : magnitude ≤ a) :
    (C - 1) * a ≤ -magnitude + C * a := by
  rw [Int.sub_mul]
  omega

/-- With C≥2, the intervening firing forces enough growth at the repeated label. -/
theorem repeatedLabel (C a b : Int) (hC : 2 ≤ C) (ha : 0 ≤ a)
    (hb : (C - 1) * a ≤ b) : (C - 1) * a ≤ -a + C * b := by
  have h1 : a ≤ (C - 1) * a := by
    have h := Int.mul_le_mul_of_nonneg_right (show 1 ≤ C - 1 by omega) ha
    simpa using h
  have nonneg : 0 ≤ b := by omega
  have twice : b + b ≤ C * b := by
    have h := Int.mul_le_mul_of_nonneg_right hC nonneg
    omega
  omega

end CoxeterOrbit

#print axioms CoxeterOrbit.restoresNeighbor
#print axioms CoxeterOrbit.repeatedLabel
