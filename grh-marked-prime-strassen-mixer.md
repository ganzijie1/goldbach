# GRH Marked-Prime Mixer and the Strassen Assembly Interface

## 1. A linked ratio coefficient has a prime atom

For the one-sided ratio coefficient

`c(n)=n^(-alpha)prod_(p|n)(1-p^(alpha-gamma))`,        `(MPS1)`

put

`c(p)=p^(-alpha)(1-p^(alpha-gamma))`.

Assume

`Re(alpha)=1/2`, `Re(gamma)=1/2+eta`, `eta>0`.

Let `q` be prime, `G=F_q^*`, and let `P` denote a dyadic prime interval
`P<p<=2P`, with `p!=q`.  For a smooth function `V` supported in `(1,2)`
and a Mellin parameter `z` on `Re(z)=0`, define the residue kernel

`k_(P,z)(r)=sum_(p mod q=r)c(p)p^(-z)V(p/P)`.          `(MPS2)`

Convolution by this kernel on `l2(G)` has multiplicative-character
eigenvalues

`lambda_(P,z)(chi)=sum_p c(p)p^(-z)V(p/P)bar(chi(p))`.
                                                               `(MPS3)`

This is an ordinary order-two tensor after the arithmetic prime leg has
been contracted.  Unlike the complete reciprocal kernel, its nonprincipal
eigenvalues have a genuine GRH estimate.

## 2. GRH gives a local spectral gap

For every nonprincipal character modulo `q`, Dirichlet GRH gives

`theta(x,chi)=sum_(p<=x)chi(p)log p`

` <<x^(1/2)log^2(qx)`.                                `(MPS4)`

Smooth partial summation, first with exponent `alpha+z` and then with
`gamma+z`, yields uniformly on fixed-polynomial height ranges

`|lambda_(P,z)(chi)|`

` <<_(V,A)(1+|Im alpha|+|Im gamma|+|Im z|)^A`

`   *log^2(qP(2+|Im alpha|+|Im gamma|+|Im z|))/log P`.
                                                               `(MPS5)`

The second term actually gains `P^(-eta)`; `(MPS5)` keeps the robust common
envelope.  In contrast,

`||k_(P,z)||_1<<sqrt(P)/log P`                         `(MPS6)`

on bounded height ranges.  Thus on the mean-zero character sector the
convolution operator gains

`P^(-1/2) polylog(qP)`                                `(MPS7)`

relative to the coefficient-blind Young bound.  This saving is arithmetic:
it comes from GRH in `(MPS4)`, not from the tensor spectrum alone.

Let `Pi_0` remove the principal character.  Fourier diagonalization gives
the exact operator identity

`||Pi_0 K_(P,z) Pi_0||_(2->2)`

` =max_(chi!=1)|lambda_(P,z)(chi)|`.                  `(MPS8)`

This is the local connector that the positive Euclidean/Strassen calculus
was previously missing.

## 3. Exact one-mark sector of the ratio coefficient

Let `m` be free of every prime in the interval `P`, and let `W` be a smooth
product cutoff.  The part of the linked coefficient containing exactly one
interval prime to exponent one is

`C_(P,1)(r)=sum_(p in P,m P-free)c(p)c(m)`

` *W(pm/X)1_(pm mod q=r)`.                            `(MPS9)`

Mellin inversion gives the exact convolution integral

`C_(P,1)=1/(2pi i)int_(Re z=0) Wtilde(z)X^z`

` *[k_(P,z)*f_(P,z)] dz`,                             `(MPS10)`

where

`f_(P,z)(r)=sum_(m P-free,m mod q=r)c(m)m^(-z)`.

Consequently `(MPS5)--(MPS8)` control the centered residue vector in this
one-mark sector with only the Mellin `L1` cost and the linked coefficient
energy of `f_(P,z)`.

For two distinct interval primes, if

`k=sum_p c(p)delta_p`,

then the unordered squarefree prime measure is exactly

`e_2(k)=1/2[k*k-sum_p c(p)^2delta_(p^2)]`.             `(MPS11)`

Higher sectors are the elementary convolution powers encoded by

`prod_(p in P)(delta_1+t c(p)delta_p)`.                `(MPS12)`

Thus repeated-prime diagonals are explicit rather than hidden in an
arbitrary tensor norm.

## 4. Where OpenAI Euclidean geometry and Strassen enter

Each dyadic interval supplies a prime-residue tensor with centered
contractive price bounded by `(MPS5)`.  Tensor products multiply the
character eigenvalues, and the local multiplication map on `G` restricts
the tensor product to convolution.  Therefore gains already proved on
independent marked-prime legs multiply under Strassen powers.

The OpenAI tagged-permutation and Hilbert-placement results can then:

1. keep prime-interval, conductor and Mellin labels exposed;
2. impose distinct-prime tags and route their local multiplication maps;
3. combine `O(log q)` dyadic alternatives with subpower geometric and
   direct-sum overhead;
4. preserve the product of the arithmetic connector gains.

This is a valid use of the Euclidean tensor framework: it assembles local
GRH savings without replacing them by an `l1` sum.  The framework does not
prove `(MPS5)`, and its catalyst gap remains invariant under nonzero scalar
rescaling.

## 5. What remains before a Ratios or spectral-hypothesis proof

Equations `(MPS9)--(MPS12)` do not yet partition the complete `2/2` Ratios
remainder with a negligible error.  A full proof still needs:

1. a squarefree marked-prime partition over many intervals, with exact
   weights for numbers having several available marks;
2. control of interval-squareful terms and numbers with no admissible mark
   after residue grouping, not merely in integer `l2`;
3. simultaneous subtraction of the diagonal and swapped approximate-
   functional-equation terms;
4. a connected estimate when the same character runs through both linked
   ratio sides;
5. primitive composite-conductor descent and the moving-height uniformity.

The fourth item is decisive.  Bounds for each one-sided centered residue
vector do not by themselves identify the correlated two-sided Ratios main
terms.  Claiming otherwise would amount to proving binary Goldbach from
GRH alone.  The present result supplies a real local mixer and a rigorous
OpenAI/Strassen assembly interface, not the final connected covariance.

## 6. Verification

`verify_grh_marked_prime_strassen_mixer.py` checks finite-group convolution
diagonalization, the centered operator norm, the exact one-mark residue
identity, the distinct two-mark correction `(MPS11)`, convolution under
tensor composition and the trivial-versus-nonprincipal gain arithmetic.

Primary analytic input: the standard GRH explicit-formula bound `(MPS4)`
for primitive Dirichlet characters.  The tensor assembly statements use
the authoritative local OpenAI manuscript, especially `build/prices.tex`,
`build/catalysts.tex`, `build/width.tex`, and `build/hilbert.tex`.

