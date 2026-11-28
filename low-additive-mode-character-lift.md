# Low Additive Modes in the Character Frame

## Exact lift

The path-Laplacian reduction leaves only
`K=(log N)^(1+epsilon)` smooth additive modes. Use the full symmetric
`N`-cell split path; the already proved endpoint-block estimate permits this
replacement at `o(delta_N)` cost. Reflection symmetry gives zero for every
odd Dirichlet-path mode. A surviving mode has index `k=2m` and

`sin(pi k n/N)=sin(2pi m n/N)=Im e(mn/N)`.            `(PEM)`

Thus no modulus `2N` is introduced after the exact parity projection. On the
unit group modulo `N`, the surviving mode has the exact character expansion

`e(mn/N)=1/phi(N) sum_(chi mod N) c_m(chi)chi(n)`,

`c_m(chi)=sum_(a in U_N)e(ma/N)conj(chi(a))`.          `(GAL)`

For a primitive character and `(m,N)=1`, `c_m(chi)` is a Gauss sum:

`c_m(chi)=chi(m)tau(conj(chi))`.

The exponential identity alone contains both character parities.  The
parity relevant to the arithmetic measure is fixed only after the cumulative
path coefficient is integrated by parts. The
coprimality restriction puts every atomic split in `U_N`; the continuous
singular-series/Beta model is not supported on `U_N` and must be subtracted
through its explicit Fourier integral rather than through `(GAL)`. The
parity twist still turns
the congruence `n=-k mod N` into the fixed-total relation `n+k=N` below the
modulus.

If `nu_N` is the exactly centered normalized split measure and `F_N` its
cumulative function, integration by parts identifies the surviving path
coefficient without any discretization ambiguity:

`int_0^1 F_N(u)sin(2pi m u)du
 =1/(2pi m)int_0^1[cos(2pi m u)-1]dnu_N(u)`.          `(PCM)`

The cosine atom is the real part of `(GAL)`, the constant `-1` is the terminal
mass, and the continuous model has an explicit Fourier integral.  Since
`c_(-m)(chi)=chi(-1)c_m(chi)`, this real part selects **even** characters:

`cos(2pi mn/N)-1`

`=1/phi(N) sum_(chi even)[c_m(chi)-c_0(chi)]chi(n)`. `(ECM)`

Therefore `(PEM)+(PCM)+(GAL)` is the exact chain from the reflected path mode
to an even-character covariance.  The sine in `(PEM)` is a basis function
for the cumulative path; it is not the raw-measure test.  The earlier
odd-character identification is corrected in
`even-cosine-character-correction.md`.

## No hidden dimensional collapse

For prime modulus `q`, restrict the modes `m=1,...,K<q` to
`U_q={1,...,q-1}`. Their Gram matrix is

`G_(m,l)=sum_(n=1)^(q-1)e((m-l)n/q)=q delta_(m,l)-1`.

Hence

`G=qI_K-11^*`,

with eigenvalues `q` of multiplicity `K-1` and `q-K` once. The condition
number is `q/(q-K)=1+O(K/q)`. In particular, the `K` low additive modes remain
linearly independent and almost orthogonal after the character lift.  The
Gauss transform moves them into multiplicative coordinates but does not
compress them to one scalar statistic.

`verify_low_additive_character_lift.py` checks the character reconstruction,
Gauss magnitudes and exact Gram spectrum for every odd prime through 127.

For a general modulus, the same Gram matrix is Toeplitz with Ramanujan sums:

`G_(m,l)=c_N(m-l)`.

Writing `d=gcd(N,m-l)`, the exact formula is

`c_N(m-l)=mu(N/d) phi(N)/phi(N/d)`.                  `(RAM)`

For `1<=m,l<=K<N`, `d<=K`. The standard lower bound for Euler's totient
therefore gives, uniformly off the diagonal,

`|c_N(m-l)|/phi(N)
 <=1/phi(N/d)<<K log log N/N`.

The row sum is `O(K^2 log log N/N)=o(1)` when `K` is polylogarithmic.
Gershgorin then shows that every eigenvalue is
`phi(N)(1+o(1))`. Thus the no-collapse conclusion is uniform over composite
and highly composite moduli, not a prime-modulus artifact. The verifier also
checks `(RAM)`, the composite Gram matrices and their Gershgorin bounds
through modulus 256.

## Comparison with fixed-modulus fourth moments

The low rank `K=polylog(N)` removes one obstacle: a power-saving error such as
`N^(-1/20+epsilon)` would remain small after summing these modes. It does not
remove the decisive mismatches in the Gao--Wu--Zhao fourth-moment theorem:

1. that theorem averages primitive even characters, while the Goldbach
   channel uses all even characters, an explicit principal/terminal term,
   and imprimitive conductor corrections;
2. it treats shifted central `L`-values, not the boundary-length projected
   logarithmic derivatives `Q_N(L'/L)/(1+s)`;
3. the allowed mollifier length is `N^(1/22-epsilon)`, while the exact
   fixed-total extraction reaches Dirichlet coefficients of length `N`;
4. the required model is the parity-sensitive diagonal-plus-Beta operator,
   not the ordinary fourth-moment diagonal.

Differentiating shifts can create logarithmic derivatives only within the
range where the asymptotic is uniform; it does not extend the Dirichlet
polynomial or manufacture the missing model. The favorable mode count does
not bridge this boundary-length gap.

## Exact remaining character theorem

Let `E_m(N)`, `0<=m<=K`, denote the exactly centered, Hardy-normalized smooth
additive-mode Goldbach errors left by `(PLHF)`; `E_0` is the terminal mass.
The useful replacement for the full Hilbert--Schmidt target `(Z4_N)` is the
rank-`K` parity-sensitive energy

`|E_0(N)|^2+sum_(m=1)^K |E_m(N)|^2=o(S(N)^2)`,         `(LC4)`

with the precise path-eigenvalue weights from `(H-1CB)` when restored. This
is weaker than controlling the full projected character covariance, but it
still contains the zero additive mode, hence the fixed-`N` Goldbach error.

Applying `(ECM)` to every `E_m` expresses `(LC4)` as a rank-`K` pullback of
the even-character covariance, without pretending that the path-mode
projector acts directly on the Hardy space. Opening the square produces a
low-rank `4/4` character/zero law or the low-shift circle correlation `(BFC)`.
GRH gives zero locations and local counts, not this cross-character
covariance. No audited fixed-modulus moment theorem states `(LC4)`.

## Verdict

After reflection parity and explicit model subtraction, the Gauss lift gives
an exact bridge from the polylogarithmic path spectrum
to Dirichlet characters, but no extra spectral compression: the modes are
almost orthogonal. It narrows the desired fourth-moment theorem from the full
Hardy projection to a rank-polylogarithmic covariance `(LC4)`; the remaining
obstruction is boundary-length, parity-sensitive arithmetic cancellation,
not dimension.
