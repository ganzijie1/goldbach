# Trace--Exterior--Entropy Connector for the Terminal Mode

## 1. The spectral inequality

Let `A=A^*` be trace class, with eigenvalues ordered so that

`L=|lambda_1|=||A||`.

Put

`T_2=sum_(j>=2)|lambda_j|^2`,

`R_1=(sum_(j>=2)|lambda_j|)^2/T_2`                    `(1.1)`

when `T_2>0`, and `R_1=0` otherwise.  This is the nuclear effective rank of
the spectral tail.  Let

`E_2=||wedge^2 A||_HS^2
    =sum_(i<j)|lambda_i lambda_j|^2`.                  `(1.2)`

Since

`E_2>=L^2T_2`

and

`L<=|Tr A|+sum_(j>=2)|lambda_j|
   =|Tr A|+sqrt(R_1T_2)`,

one obtains

`L^2<=|Tr A|L+sqrt(R_1)sqrt(E_2)`.

Solving this quadratic inequality gives the connector

`||A||<=1/2[|Tr A|
 +sqrt(|Tr A|^2+4sqrt(R_1)sqrt(E_2))]`.               `(TEE)`

In particular, if `Tr A=0`,

`||A||<=R_1^(1/4)E_2^(1/4)`.                         `(1.3)`

The theorem is dimension-free once the tail entropy `R_1` is retained.

## 2. Why the entropy price is necessary

For

`A_n=diag(1,-1/n,...,-1/n)`,

the trace is zero, `||A_n||=1`, the tail has `R_1=n`, and

`E_2=1/n+O(1/n^2)`.

Thus `R_1^(1/4)E_2^(1/4)->1`.  The diffuse trace-cancelling family from the
terminal no-go saturates the scale of `(1.3)`.  No universal removal of the
effective-rank price is possible.

This is the role an OpenAI Euclidean price can legitimately play: it may pay
the entropy of the cancelling tail after an arithmetic exterior gap is
known.  It cannot replace either the trace or exterior input.

## 3. Goldbach placement

The critical Goldbach compression has the trace-class factorization

`H_N^G=V_N M_(epsilon_N)J_NV_N^*`

with `V_N` Hilbert--Schmidt.  Hence `(TEE)` applies to `H_N^G`.  A sufficient
projected slow-S package is

`|Tr H_N^G|=o(S(N))`,                                 `(T1)`

`R_1(H_N^G)^(1/4)
 ||wedge^2 H_N^G||_HS^(1/2)=o(S(N))`.                 `(T2)`

The two inputs have distinct meanings:

- `(T1)` is one explicit smooth fixed-total binary Goldbach residual;
- `(T2)` is the connected four-prime/exterior estimate after paying the
  nuclear effective rank of the remaining spectrum.

Neither follows formally from GRH.  The value of `(TEE)` is that it is a
complete deterministic assembly theorem: no separate qualitative
"rank-one rigidity" assertion is needed once `(T1)`, `(T2)` are proved.

For full slow S, the same argument must be applied to trace-class finite
Hardy blocks and then combined with the already proved tail and cross-block
assembly.  The full Hilbert--Schmidt operator need not have an ordinary
trace, so `(TEE)` cannot be applied globally without that localization.

## 4. Finite-section diagnostic

For the 120-node Nystrom sections with cutoff 14, the connector gives:

| `N` | tail `R_1` | actual norm | `(TEE)` bound | ratio |
|---:|---:|---:|---:|---:|
| `10^3` | 11.61 | 0.1062 | 0.2892 | 2.72 |
| `10^4` | 16.34 | 0.0800 | 0.2009 | 2.51 |
| `10^5` | 14.89 | 0.0176 | 0.0450 | 2.56 |
| `10^6` | 16.88 | 0.00339 | 0.0118 | 3.47 |

The effective-rank price is modest in these fixed sections and the bound is
within a small constant factor.  This is evidence only.  A uniform analytic
bound for `R_1(H_N^G)` must account for the growing arithmetic rank and exact
model subtraction.

## 5. Relation to tensor spectra

`E_2` is the degree-two fermionic price, while `log R_1/4` is an entropy
penalty for the diffuse cancelling spectrum.  The trace is a signed semiring
character under direct sums and tensor products but is not monotone under
the positive restriction preorder.  Therefore `(TEE)` is not itself an
ordinary Strassen spectral point.  It is a norm-sensitive spectral assembly
inequality to be used after the signed arithmetic centering.

This distinction is essential: forcing positivity would replace `(T1)` by a
nuclear or Frobenius bound and lose the desired cancellation.

## 6. Verification

`verify_trace_exterior_entropy.py` checks `(TEE)` on random self-adjoint
matrices, the exact `A_n` scale, direct-sum and exterior formulas, and the
rank-one endpoint.
