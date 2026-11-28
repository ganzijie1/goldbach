import Mathlib.Data.Nat.ModEq
import Mathlib.Tactic

/-!
# Arithmetic support of the critical Goldbach compression

Below the modulus, the positive congruence channel is only the diagonal. The
negative congruence channel, represented as divisibility of a positive sum by
the modulus, is only the fixed-total relation `n + m = N`.
-/

namespace GoldbachTensorSpectrum

theorem diagonal_of_modEq_below_modulus {N n m : Nat}
    (hn : n < N) (hm : m < N) (h : Nat.ModEq N n m) : n = m := by
  exact h.eq_of_lt_of_lt hn hm

theorem fixed_total_of_dvd_below_modulus {N n m : Nat}
    (hn_pos : 0 < n) (hm_pos : 0 < m)
    (hn : n < N) (hm : m < N) (h : N ∣ n + m) : n + m = N := by
  exact Nat.eq_of_dvd_of_lt_two_mul (by omega) h (by omega)

end GoldbachTensorSpectrum
