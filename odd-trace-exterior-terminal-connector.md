# Odd-Trace--Exterior Connector for the Terminal Harmonic Mode

## 1. Dimension-free theorem

Let `A=A^*` be Hilbert--Schmidt, with eigenvalues ordered by

`L=|lambda_1|=||A||`.

For any odd integer `q>=3`, `A^q` is trace class.  Define

`M_q=|Tr(A^q)|`,

`E_2=||wedge^2 A||_HS^2
    =sum_(i<j)|lambda_i lambda_j|^2`.                  `(1.1)`

Let `T_2=sum_(j>=2)|lambda_j|^2`.  Then

`E_2>=L^2T_2`,                                        `(1.2)`

while the odd signed trace gives

`L^q<=M_q+sum_(j>=2)|lambda_j|^q
     <=M_q+T_2^(q/2)`.                                `(1.3)`

Using `(1.2)` in `(1.3)` and putting `X=L^q` yields

`X^2<=M_qX+E_2^(q/2)`.

Therefore

`||A||<= [1/2(M_q+sqrt(M_q^2+4E_2^(q/2)))]^(1/q)`.   `(OTEC)`

There is no dimension, rank or nuclear-entropy factor.

## 2. Exact endpoint behavior

The two obstructions missed by either statistic separately are exactly
complementary.

For a rank-one operator `A=lambda u tensor u`, one has `E_2=0` and
`M_q=|lambda|^q`, so `(OTEC)` is equality.  The terminal harmonic mode is
seen by the odd trace.

For `A=diag(lambda,-lambda)`, every odd trace vanishes, while
`E_2=|lambda|^4`; again `(OTEC)` is equality.  A sign-paired large spectrum
is seen by the exterior energy.

For the diffuse trace-cancelling family

`A_n=diag(1,-1/n,...,-1/n)`,

`Tr(A_n^q)=1-n^(1-q)->1` for odd `q>=3`.  Unlike the ordinary trace, the odd
trace does not allow many tiny eigenvalues to cancel the top mode cheaply.
This is why the effective-rank factor disappears.

## 3. Goldbach consequence

Apply `(OTEC)` to the critical compression `H_N^G`.  The cubic instance says

`||H_N^G||<=
 [1/2(|Tr((H_N^G)^3)|
 +sqrt(|Tr((H_N^G)^3)|^2
       +4||wedge^2H_N^G||_HS^6))]^(1/3)`.             `(3.1)`

Consequently the two estimates

`|Tr((H_N^G)^3)|=o(S(N)^3)`,                          `(OT3)`

`||wedge^2H_N^G||_HS^2=o(S(N)^4)`                    `(OE2)`

imply projected slow S with no separate rank-one-rigidity theorem.

This is a stricter and more operational replacement for the earlier phrase
"four-cycle estimate plus rank-one branch": the branch is captured by one
signed connected three-cycle.  Algebraically `(OT3)` is a centered cyclic
six-prime statistic, while `(OE2)` is the antisymmetric four-cycle energy.
Both retain the joint arithmetic/model subtraction.

They are not consequences of GRH currently known.  The advance is the
dimension-free deterministic closure: no trace norm, rank, positivity, or
unproved spectral regularity remains between these two arithmetic inputs and
the operator bound.

For full slow S, `(OTEC)` applies directly to every Hilbert--Schmidt Hardy
block because powers `q>=3` are trace class.  The existing remote-tail and
block-Schur modules can assemble block estimates if `(OT3)/(OE2)` are proved
uniformly with summable cross-scale decay.

## 4. Relation to OpenAI and Strassen tools

`Tr(A^q)` is an additive and tensor-multiplicative signed cycle contraction.
It is not a positive monotone Strassen spectral point after taking absolute
value.  The exterior term is positive and contractive.  Formula `(OTEC)` is
therefore a hybrid signed/positive spectral inequality:

1. the signed odd cycle detects the harmonic rank-one component;
2. the positive exterior sector detects competing large directions;
3. OpenAI Euclidean routing and diagram budgets may assemble local estimates
   after the two arithmetic cycle bounds are supplied.

This use respects the scalar-invariance obstruction: absolute amplitude
enters through actual Hilbert operator traces, not through the ordinary
restriction spectrum.

## 5. Finite-section diagnostic

For 120-node sections with cutoff 14, the cubic bound is:

| `N` | actual norm | cubic connector | ratio |
|---:|---:|---:|---:|
| `10^3` | 0.1062 | 0.1539 | 1.45 |
| `10^4` | 0.0800 | 0.0938 | 1.17 |
| `10^5` | 0.0176 | 0.0211 | 1.20 |
| `10^6` | 0.00339 | 0.00579 | 1.71 |

The connector is substantially tighter than the trace--entropy alternative
on these sections.  The table is numerical evidence for prioritizing the
cubic connected trace, not evidence for `(OT3)` or `(OE2)`.

## 6. Verification

`verify_odd_trace_exterior_connector.py` checks `(OTEC)` for odd orders
`3,5,7,9`, the rank-one and sign-paired equality cases, the diffuse
cancellation family and random finite self-adjoint matrices.
