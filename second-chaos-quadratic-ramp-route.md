# Second-chaos quadratic-ramp route

## 1. Why the pair-correlation stress test is not the final random-matrix word

The sine/CUE pair structure factor has a linear ramp. After the target Green
weight, that ramp gives a logarithmic loss. The exact Goldbach residual is not,
however, a linear zero statistic once the continuous model and the pair
contractions have been removed. Its zero-side Hilbert--Schmidt expansion is a
connected four-zero statistic. The correct random-matrix comparison is
therefore the second Wiener chaos, not another copy of pair correlation.

Let `U` be Haar distributed in `U(d)` and put

`p_k(U)=Tr(U^k)`.

The Diaconis--Shahshahani moment theorem gives, whenever the total weighted
degree is at most `d`, the same joint moments as independent complex Gaussians
`sqrt(k) Z_k`. In particular, for `2k<=d`,

`E|p_k|^2=k`, `E|p_k|^4=2k^2`.                `(DS)`

Hence the two natural connected quadratic channels satisfy

`E||p_k|^2-k|^2=k^2`,

`E|p_k^2|^2=2k^2`.                             `(QRR)`

For distinct `k,l` with `k+l<=d`, the centered variables
`|p_k|^2-k` and `|p_l|^2-l` are orthogonal. Thus the connected quadratic trace
field has a quadratic, rather than linear, low-frequency ramp.

Primary sources:

- P. Diaconis and M. Shahshahani, *On the eigenvalues of random matrices*,
  Journal of Applied Probability 31A (1994), 49--62;
- J. B. Conrey and N. C. Snaith, *In support of n-correlation*,
  https://arxiv.org/abs/1212.5537;
- V. Chandee, Y. Lee, S.-C. Liu and M. Radziwill, *Simple zeros of primitive
  Dirichlet L-functions and the asymptotic large sieve*,
  https://arxiv.org/abs/1211.6725.

## 2. Exact Green comparison

On a cycle of length `d`, let

`lambda_k=4 sin^2(pi k/(2d))`.

Use the normalized model structure factors

`F_1(k)=k/d`, `F_2(k)=(k/d)^2`.

Then

`(1/d) sum_(k<d) F_1(k)/lambda_k asymp log d`,

`(1/d) sum_(k<d) F_2(k)/lambda_k=O(1)`.         `(GC2)`

The first line is the pair-ramp obstruction. The second line shows that a
genuine connected four-zero/second-chaos law crosses the exact Green
integrability threshold. This is stronger and more relevant than assuming
GUE pair correlation alone.

## 3. The arithmetic theorem actually needed

The exact projected object is the empirical covariance

`A_N=(2/phi(N))sum_(chi odd) w_chi tensor w_chi`

and its full model is `B_N=Q_N(D_N+K_N)Q_N`. Thus the relevant second chaos is
not the square of one character wave in isolation. It is the cross-character
fourth energy of `A_N-B_N`, exactly `(Z4_N)` in
`projected-zero-fourth-moment.md`.

Let `F_N(theta)` denote the target-frequency spectral density of this exact
centered empirical covariance, retaining the odd-character projection and all
principal, imprimitive, Gamma and local-model terms. The random-matrix
calculation suggests the moving-frequency estimate

`F_N(theta)<=epsilon_N sin^2(theta/2)+E_N(theta)`       `(C4RC)`

uniformly down to `|theta| asymp 1/R`, with finite-window weights and a
Green-integrable error:

`int E_N(theta)/sin^2(theta/2) dtheta=o(S(N)^2)`. `(C4E)`

Here `epsilon_N` must contain the saving dictated by the exact block
normalization. In an independent-CUE sample-covariance model the family of
`M asymp phi(N)` odd characters would predict an additional `1/M` variance
factor. The characters at one fixed modulus are deterministic and arithmetically
coupled, so that factor is a conjectural target, not a consequence of `(DS)`.
Mere boundedness proves Green integrability but not the required little-oh
estimate. A periodized completely bounded version of `(C4RC)` would feed
directly into `(P2H)/(PCB-RE)`.

More precisely, `(Z4_N)` has two character indices. Its exact residue kernel is
the product of two order-two reflection projectors. The single-character
fourth-design law `1_(ab=cd)-1_(ab=-cd)` describes a different, diagonal
fourth moment and cannot be substituted for `(C4RC)`. The CUE calculation
therefore supplies only a candidate exponent; it cannot be transferred by
treating the characters as independent matrices or by a one-character energy
identity.

## 4. What the audited zero literature does and does not give

Rudnick--Sarnak/Conrey--Snaith `n`-correlation identifies the determinantal
unitary main term for fixed smooth tests with restricted Fourier support. The
asymptotic-large-sieve theorem proves a pair form factor averaged over
conductors and primitive characters; its main ramp is exactly
`min(|alpha|,1)`. Ratios calculations predict connected higher correlations
and arithmetic lower-order terms.

None of these statements supplies `(C4RC)`:

1. pair correlation sees the first chaos, not the centered square;
2. fixed-test `n`-correlation does not allow a singular Green test whose
   Fourier scale moves to `1/R`;
3. the large-sieve theorem averages the conductor, whereas slow S is for every
   fixed `N`;
4. the published unitary Ratios tests concern one-level density with support
   restrictions, not a uniform fixed-modulus `4/4` remainder;
5. no cited theorem identifies the exact `D_N+K_N` subtraction with all Wick
   contractions of the parity-twisted zero field or proves the predicted
   cross-character sample gain.

## 5. Consequence

The earlier statement "GUE cannot prove P2H" must be read precisely: GUE
*pair statistics* cannot. A connected second-chaos law has the correct
quadratic exponent and is now a viable route. The remaining work is arithmetic
and uniform: prove the exact four-zero model subtraction, its fixed-modulus
moving-frequency error, and the required amplitude saving. Claiming the
quadratic ramp directly from pair correlation would still be invalid.
