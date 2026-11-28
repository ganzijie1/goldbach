# Volterra Block Trace--Exterior Connector

## 1. Structural block form

Split the Hardy space at `N/2`:

`H_N=L2((0,N/2),dmu_N) direct_sum L2((N/2,N),dmu_N)`.

The exact edge-sum kernel `(CV3)` vanishes when both variables are below
`N/2`.  When both are above `N/2`, the support mask is identically one and
the kernel is the rank-two sum from `(TM1)`.  Therefore

`H=[[0,B],[B^*,C]]`, `rank(C)<=2`.                    `(VB1)`

This holds for the complete centered Goldbach compression, before any
stopped or low-mode expansion.

## 2. Exterior control of the cross block

Let `s=||B||`.  Choose unit vectors `x` in the lower half and `y` in the
upper half with `|<x,By>|` arbitrarily close to `s`.  On the two-dimensional
space spanned by `(x,0)` and `(0,y)`, the compression of `H` is

`[[0,<x,By>],[<B y,x>,<Cy,y>]]`.

Its determinant is `-|<x,By>|^2`.  This determinant is the diagonal matrix
coefficient of `wedge^2H` on `(x,0) wedge (0,y)`.  Hence

`||B||^2<=||wedge^2H||_op`.                            `(VB2)`

No dimension, rank or entropy factor occurs.

## 3. Trace control of the upper block

Let the at most two nonzero eigenvalues of `C` be `c_1,c_2`.  Orthogonal
compression on exterior powers gives

`|c_1c_2|<=||wedge^2C||_op<=||wedge^2H||_op`.         `(VB3)`

Also

`Tr(H)=Tr(C)=c_1+c_2`.                                 `(VB4)`

If `L=max(|c_1|,|c_2|)`, the other eigenvalue has modulus at most
`sqrt(|c_1c_2|)`.  Thus

`||C||<=|Tr(H)|+||wedge^2H||_op^(1/2)`.               `(VB5)`

Combining `(VB1)`, `(VB2)` and `(VB5)` proves the dimension-free connector

`||H||<=|Tr(H)|+2||wedge^2H||_op^(1/2)`

`     <=|Tr(H)|+2||wedge^2H||_HS^(1/2)`.              `(VBTEC)`

In the notation `E_2=||wedge^2H||_HS^2`, the second term is `2E_2^(1/4)`.

## 4. Consequence for projected slow S

The trace is exactly the terminal scalar:

`Tr(H)=4pi M_1(N/2)`.                                  `(VB6)`

The shortest exterior input is only

`||wedge^2H||_op=s_1(H)s_2(H)=o(S(N)^2)`.             `(VE-OP)`

Together with `(TW-G)`, `(VBTEC)` immediately proves projected slow S.
No sum over the remaining singular values is required.

The complete exterior formula gives the stronger sufficient estimate

`E_2=(2pi)^4[int rLU+int sQS]`.                        `(VB7)`

Therefore the two scalar estimates

`M_1(N/2)=o(S(N))`                                    `(TW-G)`

and

`int rLU+int sQS=o(S(N)^4)`                           `(VE-SCALAR)`

imply directly

`||H_N^G||=o(S(N))`.                                  `(VB-S)`

The cubic target `(AT3)` and the odd-trace connector are no longer needed
for projected slow S.  They remain valid independent tools, but the exact
Volterra block form makes the ordinary trace sufficient here.

This is stronger than the generic trace--exterior--entropy theorem.  A
general trace-zero operator can hide one large eigenvalue in a diffuse tail;
`(VB1)` forbids that escape because the lower block is zero and the only
unpaired upper sector has rank at most two.

## 5. Remaining arithmetic content

`(VBTEC)` closes the deterministic spectral problem. It does not prove the
two arithmetic inputs. By `terminal-trace-fixed-weight-interface.md`,
`(TW-G)` is already a fixed positive weighted Goldbach asymptotic. The
minimal second input `(VE-OP)` is a two-singular-direction fixed-target
covariance law. By `complete-volterra-exterior-order-formula.md`,
`(VE-SCALAR)` is an explicit positive, but stronger, interval-discrepancy
condition implying `(VE-OP)`. None follows from Dirichlet GRH or the current
exceptional-set theorems.

## 6. Verification

`verify_volterra_block_connector.py` checks:

- exact rank-two upper blocks and the trace/product identities;
- the cross-block exterior minor `(VB2)`;
- exterior contraction for upper compressions;
- `(VBTEC)` on random real and rational block operators;
- the sharper operator-exterior form using `s_1s_2`;
- rank-one, sign-paired and pure-cross stress families.
