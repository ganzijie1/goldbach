# Reflected Dilation--Cauchy Audit

## 1. Fixed-target statement

Let `N>=3`, let `Z` be a finite set of integers `z>=D>=1`, and let
`|a_(z,m)|,|b_(z,l)|<=1`. The endpoint weights may depend arbitrarily on
the current `z`. For arbitrary complex coefficients `c_z`, define

`S_N=sum_(z in Z)c_z
       sum_(m,l>=1; z m+l=N)a_(z,m)b_(z,l)`.           `(1.1)`

Then

`|S_N|
 <=N D^(-1/2) sum_(z in Z)|c_z|`.                     `(RDC)`

More generally, for the equation `z m+e l=N`, `e>=1`,

`|sum_z c_z sum_(zm+el=N)a_(z,m)b_(z,l)|
 <=N (De)^(-1/2) sum_z|c_z|`.                         `(1.2)`

The estimate is pointwise in `N`; there is no target averaging, GRH input,
or distributional assumption on `a,b,Z`.

For the harmonic coefficients appearing in centered-prime expansions,
`c_z=1/z`, put `V_Z=sum_z1/z`. Then

`|S_N|<=N V_Z/sqrt(D)`.                               `(1.3)`

This is a valid pointwise estimate, but Section 3 shows that it is weaker
than direct solution counting.  It is therefore not a connector saving.

## 2. Proof by Hardy dilation

For each `z`, on the unit circle write

`A_z(alpha)=sum_(1<=m<N/z)a_(z,m)e(alpha z m)`,

`B_(z,e)(alpha)=sum_(1<=l<N/e)b_(z,l)e(alpha e l)`.    `(2.1)`

Fourier coefficient extraction gives exactly

`S_N=sum_z c_z int_0^1
 A_z(alpha)B_(z,e)(alpha)e(-alpha N)dalpha`.           `(2.2)`

For each fixed `z`, dilation preserves orthogonality and Parseval gives

`||sum_(m<N/z)a_(z,m)e(alpha z m)||_2
 <=sqrt(N/z)<=sqrt(N/D)`.                              `(2.3)`

Likewise `||B_(z,e)||_2<=sqrt(N/e)`. Apply Cauchy--Schwarz to each
integral in (2.2), then the triangle inequality in `z`. This gives

`|S_N|<=sum_z|c_z| N/sqrt(ze)
       <=N(De)^(-1/2)sum_z|c_z|`,                     `(2.4)`

which proves (1.2); `e=1` proves `(RDC)`.

The proof is stable under Hilbert-valued amplification: replace the scalar
coefficients by vectors and the product by a contraction-valued bilinear
pairing. Parseval, the triangle inequality and Cauchy--Schwarz are unchanged.
The allowed `z` dependence includes progression tests, endpoint cutoffs and
already conditioned contraction-valued trace factors.

## 3. Comparison with the counting baseline

For each fixed `z`, the number of positive solutions of `zm+e ell=N` is at
most

`min(N/z,N/e)=N/max(z,e)`.                             `(3.1)`

Consequently direct termwise counting gives

`|S_N|<=N sum_z |c_z|/max(z,e)`.                      `(3.2)`

Since `max(z,e)>=sqrt(ze)`, every summand in (3.2) is no larger than the
corresponding Cauchy bound in (2.4).  In particular, if `z>=D`,

`|S_N|<=N/max(D,e) sum_z|c_z|`,                       `(3.3)`

which is at least as strong as `(RDC)`.  For harmonic coefficients
`c_z=1/z` and `e=1`, the contrast is explicit:

`counting: N sum_z z^(-2)`,

`Cauchy:   N D^(-1/2) sum_z z^(-1)`.                 `(3.4)`

The second quantity is generally larger.  Thus the factor `D^(-1/2)`
cannot be called a relative saving against the natural fixed-total edge;
that edge already thins by the solution density `1/z`.

## 4. Role in the reflected OpenAI trace

The one-sided OpenAI proof must estimate

`sum_v sum_z z^(-1)lambda(v)lambda(v+h z)`,            `(4.1)`

where the two factors occupy translated intervals. Its rough-shift lemma
therefore loses `sqrt(h)` and `h` before the high trace is assembled.

After folding to a fixed total, the corresponding nonempty centered term has
the form

`sum_z z^(-1)sum_(z m+l=N)lambda(m)lambda(l)`,         `(4.2)`

possibly with fixed progression, endpoint, or Hilbert contraction factors.
Equation `(RDC)` controls this expression without a growing-shift loss, but
the counting comparison above shows that it does not add cancellation.  It
therefore cannot replace the Popoviciu, CRT, rank, or signed arithmetic
connector required by the reflected trace.

The same statement remains valid when the other coefficient `e` is exposed.
It is useful as a normalization check, not as an AFEC certificate.

## 5. Sharp boundary

For `D=1`, take `Z={1}` and choose every `a_(1,m)=b_(1,l)=1`. Then

`S_N=N-1`,                                            `(5.1)`

so `(RDC)` has the correct order and supplies no small factor. This is
exactly the zero-label branch: after the successful and mixed stopped states
are recombined, it is the original fixed-total `Lambda` channel.

The example confirms that no small factor is available at the zero label.
Together with Section 3, it also shows that the displayed Cauchy estimate
does not prove the nonzero-label branches: there it is already dominated by
the elementary counting bound.  Genuine cancellation must enter elsewhere.

## 6. Verification

`verify_reflected_dilation_cauchy.py` checks the coefficient identity, the
exact rational Cauchy inequality, and the stronger termwise counting bound
for deterministic sign sequences, many targets, and multiple coefficient
sets.
