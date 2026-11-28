import OAI.LinearAlgebra.SpectralBooks.SpanValue

/-!
# Scalar invariance of the ordinary tensor asymptotic spectrum

Ordinary tensor restriction allows arbitrary local linear maps. Therefore a
nonzero scalar multiple of a tensor is restriction-equivalent to the original
tensor, and every normalized spectral point has the same value on both.
-/

namespace OAI
namespace LinearAlgebra
namespace SpectralBooks
namespace SiteTensor

universe v

open scoped NNReal

variable {I K : Type*} [Fintype I] [Nonempty I] [Field K]
  {A : I → Type v} [∀ i, Fintype (A i)]
  (phi : normalizedSpectrum ((· ≤ ·) : TensorClass.{v} I K → _ → Prop))

theorem coeffValue_smul_eq_of_ne_zero (c : K) (hc : c ≠ 0)
    (T : (∀ i, A i) → K) :
    coeffValue phi (c • T) = coeffValue phi T := by
  apply le_antisymm
  · exact coeffValue_smul_le phi c T
  · have h := coeffValue_smul_le phi c⁻¹ (c • T)
    simpa [hc] using h

end SiteTensor
end SpectralBooks
end LinearAlgebra
end OAI
