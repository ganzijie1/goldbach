# Terminal Harmonic Mode: Feshbach and Calibrated-Exterior No-Go

## 1. Pointed Feshbach decomposition

Let `A=A^*` be compact and let `e` be a unit vector.  With
`P=e tensor e` and `Q=I-P`, write

`A=[[a,b^*],[b,C]]`,

where

`a=<Ae,e>`, `b=QAe`, `C=QAQ`.                         `(1.1)`

For `lambda` outside the spectrum of `C`, the pointed eigenvalue equation is

`lambda-a-<b,(lambda-C)^(-1)b>=0`.                    `(FES)`

This is the exact Feshbach--Schur complement.  It does not estimate `a`.
The family

`A_alpha=alpha e tensor e`

has `b=C=0`, arbitrary `a=alpha`, and every exterior sector of degree at
least two equal to zero.  Thus no theorem using only the orthogonal tail,
the coupling, or higher exterior curvature can bound the terminal scalar.

For the Goldbach-visible vector, the scalar is exactly

`a_N=<H_N^G e_N^G,e_N^G>`,

which is the weighted binary Goldbach error after the known normalization.
Feshbach reduction therefore isolates the desired arithmetic statement; it
does not weaken it.

## 2. Trace plus fixed exterior sectors still fails

One might try to recover the rank-one mode from a trace conservation law.
Even granting exact trace zero is insufficient without a rank or trace-norm
bound.  Put

`A_n=diag(1,-1/n,...,-1/n)`

with `n` copies of `-1/n`.  Then

`Tr A_n=0`, `||A_n||=1`.

For fixed `k>=2`, the degree-`k` exterior Hilbert energy is

`e_k(s(A_n)^2)
 =binom(n,k)n^(-2k)+binom(n,k-1)n^(-2(k-1))
 =O_k(n^(-(k-1)))`.                                  `(2.1)`

It tends to zero for every fixed `k`, while the operator norm stays one.
The large rank of the diffuse cancelling tail is the missing price.  A
growing hierarchy can recover the spectrum only by retaining that entropy;
no fixed replica order closes the terminal mode.

## 3. Fixed calibration turns into Frobenius energy

Adjoining a known nonzero calibration block does make rank one visible, but
only by inserting a stronger positive energy.  For singular-value elementary
symmetric polynomials,

`e_2(B direct_sum A)
 =e_2(B)+e_1(B)e_1(A)+e_2(A)`.                        `(CAL)`

Here `e_1(A)=||A||_HS^2`.  With the scalar calibration `B=[1]`,

`e_2([1] direct_sum A)=||A||_HS^2+e_2(A)`.            `(3.1)`

Thus an exterior estimate for the calibrated operator contains the full
positive Hilbert--Schmidt residual.  In the Goldbach problem this is the
fixed-target four-prime estimate `(FFM)`, which is stronger than slow S and
is not supplied by GRH.

The Hermitian chiral dilation has the same issue.  For

`D(A)=[[0,A],[A^*,0]]`,

each singular value of `A` occurs twice, and

`e_2(D(A))=2||A||_HS^4-||A||_(S_4)^4`.                `(3.2)`

It certainly controls `||A||`, but proving it small is again a positive
Frobenius/fourth-moment theorem.  The dilation creates visibility by paying
exactly the cancellation that the original centered operator was meant to
retain.

## 4. The trace of the critical compression is arithmetic

Whenever the trace is justified for the critical Goldbach compression,
the rank-one integral formula gives

`Tr H_N^G=int_(0,N)<a_(N-t),a_t> d sigma_N(t)`.        `(4.1)`

This is not identically zero.  It is another smooth fixed-total Goldbach
residual, with an explicit positive feature weight.  Therefore a small-trace
input would already be a new every-target binary-prime theorem.  The full
Li--Liu residual is only Hilbert--Schmidt a priori, so an unqualified trace
conservation law is unavailable there as well.

## 5. Relative Hodge interpretation

Four-cycle curvature is an upper Hodge energy.  Its kernel consists of
row-plus-column gauge fields, including the terminal separable mode.  A
relative or Dirichlet Hodge theorem controls the kernel only after boundary
data are supplied.  For a rectangular field `x`, the anchored identity

`x_(ij)=Delta_(i,a;j,b)x+x_(ib)+x_(aj)-x_(ab)`         `(5.1)`

makes this explicit.  The last three terms are boundary/gauge data.

In the Goldbach--Hardy operator those boundary data contain the terminal
cumulative mass.  Calling them a Steklov trace, harmonic coordinate, Schur
complement, or calibration leg does not estimate them.  A viable proof must
insert a genuinely arithmetic boundary theorem or couple the terminal mode
to a new signed statistic not implied by exterior positivity.

## 6. Consequence for the proof search

The following proposed closures are now ruled out as formal deductions:

1. four-cycle or exterior smallness alone;
2. Feshbach reduction without an estimate of its scalar block;
3. exact trace zero plus finitely many fixed exterior sectors;
4. a fixed calibration or chiral dilation whose cost is then ignored;
5. relative Hodge control without terminal boundary data.

The remaining positive targets are unchanged but more sharply separated:
an every-target estimate of the terminal Goldbach scalar, and a connected
weighted four-cycle estimate for the non-harmonic tail.  OpenAI Euclidean
routing can assemble the two after both local gaps are proved.

## 7. Verification

`verify_terminal_harmonic_no_go.py` checks the Feshbach determinant identity,
the rank-one family, formula `(2.1)`, calibrated exterior identity `(CAL)`,
the chiral-dilation formula and the anchored relative-Hodge identity.
