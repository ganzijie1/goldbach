import Lake

open Lake DSL

package GoldbachTensorSpectrum where
  version := v!"0.1.0"

require mathlib from ".lake/packages/mathlib"

lean_lib OAI where
  srcDir := "../../tmp/pdfs/openai-tensor-euclidean/repo/lean"
