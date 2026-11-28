import Mathlib

namespace GoldbachTensorSpectrum

theorem divides_sum_mode (p : ℝ) :
    (p - 1) / p ^ 2 + (p - 1) / p ^ 2 = 2 * (p - 1) / p ^ 2 := by
  ring

theorem divides_difference_mode (p : ℝ) :
    (p - 1) / p ^ 2 - (p - 1) / p ^ 2 = 0 := by
  ring

theorem nondivides_sum_mode (p : ℝ) (hp : p ≠ 0) :
    (p - 1) / p ^ 2 - 1 / p ^ 2 = (p - 2) / p ^ 2 := by
  field_simp
  ring

theorem nondivides_difference_mode (p : ℝ) (hp : p ≠ 0) :
    (p - 1) / p ^ 2 + 1 / p ^ 2 = 1 / p := by
  field_simp
  ring

theorem divides_local_density (p : ℝ) (hp : p ≠ 0) (hp1 : p ≠ 1) :
    (1 - 1 / p) / (1 - 1 / p) ^ 2 = p / (p - 1) := by
  field_simp

theorem nondivides_local_density (p : ℝ) (hp : p ≠ 0) (hp1 : p ≠ 1) :
    (1 - 2 / p) / (1 - 1 / p) ^ 2 = p * (p - 2) / (p - 1) ^ 2 := by
  field_simp

theorem divides_whitened_mode (p : Real) (hp : Ne p 0) (hp1 : Ne p 1) :
    (2 * (p - 1) / p ^ 2) / ((p - 1) / p ^ 2) = 2 := by
  field_simp

theorem nondivides_whitened_sum_mode (p : Real) (hp : Ne p 0) (hp1 : Ne p 1) :
    ((p - 2) / p ^ 2) / ((p - 1) / p ^ 2) = (p - 2) / (p - 1) := by
  field_simp

theorem nondivides_whitened_difference_mode (p : Real) (hp : Ne p 0)
    (hp1 : Ne p 1) :
    (1 / p) / ((p - 1) / p ^ 2) = p / (p - 1) := by
  field_simp

end GoldbachTensorSpectrum
