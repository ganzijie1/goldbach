# Parity cross-residue KLM route to the zero mode

## 1. The missing statistic is an anti-diagonal, not a residue diagonal

For characters modulo an integer `N>2`, and in particular an even Goldbach
target `N`, let

`G_(chi,psi)(x,T)`

denote the two-sided zero-pair kernel used by Kandhil--Languasco--Moree, with
any fixed admissible height weight. Define its two-residue transform

`K_N(a,b;x,T)`

`=sum_(chi,psi mod N) conjugate(chi(a))psi(b)G_(chi,psi)(x,T)`. `(CRK)`

The published KLM statistic is the diagonal

`F_N(x,T;a)=K_N(a,a;x,T)`.

The parity-twisted diagonal in character space is instead the residue
anti-diagonal average

`1/phi(N) sum_(a in U_N) K_N(a,-a;x,T)`

`=sum_(chi mod N)chi(-1)G_(chi,chi)(x,T)`.             `(PAD)`

This follows immediately from character orthogonality:

`phi(N)^(-1)sum_a conjugate(chi(a))psi(-a)`

`=psi(-1)1_(chi=psi)`.

After reflecting the second zero family, `(PAD)` has the same character
parity and sum-to-difference orientation as the zero-wave covariance in
`parity-twisted-zero-resolvent-law.md`. Thus `(PAD)`, rather than
`F_N(x,T;-1)`, is the KLM-side object naturally associated with the terminal
Goldbach mode.

## 2. Exact prime-side Goldbach head at an even modulus

Let `R_a(N,t)` be the leading KLM prime polynomial for residue `a` at `x=N`:

`R_a(N,t)=-phi(N)/sqrt(N) [`

`sum_(n<=N,n=a mod N)Lambda(n)(N/n)^(-1/2+it)`

`+sum_(n>N,n=a mod N)Lambda(n)(N/n)^(3/2+it)]`.

Form the cross-residue parity average

`P_N(t)=phi(N)^(-1)sum_(a in U_N)R_a(N,t)conjugate(R_(-a)(N,t))`. `(CRP)`

Character orthogonality on the prime side imposes

`n+m=0 mod N`.

For the head--head piece `1<=n,m<N`, this congruence is exactly `n+m=N`.
Consequently

`P_N^head(t)=phi(N)/N^2 sum_(n+m=N,(nm,N)=1)`

`Lambda(n)Lambda(m)sqrt(nm)(m/n)^(it)`.                `(GHH)`

At `t=0`, `(GHH)` is a smooth central Goldbach representation function; on
any compact split interval its factor `sqrt(nm)/N` is bounded above and below.
The omitted nonunit representations are the proper-prime-power and possible
central `N=2p` corrections already separated in `(PTZR)`. This is the actual
even-target connector, not merely a prime-modulus scale analogy.

## 3. Exact even--odd polarization

There is a positive-statistic realization of the real part of the missing
anti-diagonal. For any zero-wave coefficients `z_chi`, put

`E_a=sum_(chi even)conjugate(chi(a))z_chi`,

`O_a=sum_(chi odd)conjugate(chi(a))z_chi`.

Since `conjugate(chi(-a))=chi(-1)conjugate(chi(a))`, the full residue waves
satisfy

`Sigma_a=E_a+O_a`, `Sigma_(-a)=E_a-O_a`.

Therefore

`Re[Sigma_a conjugate(Sigma_(-a))]=|E_a|^2-|O_a|^2`. `(EOP)`

Equivalently, the parity anti-diagonal is the difference between the positive
KLM statistics restricted to even and odd characters. On the prime side,
even-character orthogonality produces the sum of the progressions `a` and
`-a`, while odd-character orthogonality produces their difference.

This removes the need to estimate an arbitrary residue matrix entry, but it
does not create a saving. The two parity energies have the same main-sized
diagonal. The Goldbach signal is their lower-order difference, so separate
relative `o(1)` asymptotics are insufficient unless their remainders are
correlated and smaller than the desired difference. A useful theorem must
evaluate the parity difference directly after common-model subtraction.

There is, however, a rigorous large-height balance for the full leading
prime polynomial. The supports of `R_a(N,t)` and `R_(-a)(N,t)` are disjoint
for `N>2`. The cross form of the Montgomery--Vaughan mean-value theorem
therefore has no `2T` diagonal and gives

`int_(-T)^T P_N(t)dt << phi(N)N log N`,              `(LHPB)`

uniformly in `T>=1`. Indeed, for a Dirichlet polynomial with coefficients
`alpha_n`, its off-diagonal mean-value error is
`O(sum_n n|alpha_n|^2)`. Summing the head and square-summable tail of the KLM
coefficient gives `O(phi(N)^2 N log N)` over all unit residue classes; the
`1/phi(N)` average in `(CRP)` gives `(LHPB)`. Cauchy--Schwarz handles the
paired residue classes. At the natural common scale `phi(N)T log N`,
`(LHPB)` proves asymptotic even--odd balance when `T/N->infinity`.

This theorem is deliberately not a zero-mode proof. It is a long-height
average; it permits a coherent peak of size `asymp N` at `t=0`, precisely the
size of the weighted Goldbach head in `(GHH)`.

## 4. Why the published KLM theorem does not imply `(PAD)`

Knowing every `K_N(a,a)` does not determine the anti-diagonal average. On the
residue space `C^(U_N)`, the positive semidefinite matrices

`H_0=I`, `H_1=11^*`

have the same diagonal, but for `N>2`

`phi(N)^(-1)sum_a H_0(a,-a)=0`,

`phi(N)^(-1)sum_a H_1(a,-a)=1`.                       `(ADG)`

Thus positivity and all scalar same-residue estimates leave an order-one
anti-diagonal ambiguity. This is a second, concrete tomography obstruction:
the earlier Gauss-mode gap concerned dense Fourier vectors, whereas `(ADG)`
concerns the terminal reflection permutation itself.

There is also a height-localization obstruction. Integrating `(GHH)` over
`[-T,T]` replaces each split by

`2sin(T log(m/n))/log(m/n)`.

Except for the separately explicit central representation `N=2p`, the head
has no `m=n` diagonal. The large-height mean value used by KLM therefore
suppresses the fixed-split Goldbach coefficient seen at `t=0`. A large-`T`
cross-residue asymptotic, by itself, cannot be specialized to the point value.

## 5. Height localization and the precise new theorem

The zero-mode route requires a **model-centered cross-residue local law**.
One sufficient form is a matrix-valued explicit-formula estimate for
`K_N(a,b)` which:

1. controls the reflection anti-diagonal average `(PAD)` after subtracting
   the principal, imprimitive, Gamma and local-density contractions;
2. permits the Mellin tests corresponding to fixed compact split weights,
   rather than only the large-height box average;
3. is uniform for every growing conductor and retains the exact
   `chi(-1)` parity;
4. supplies the little-oh amplitude required by `(PTZR)`, or its periodized
   completely bounded extension for full slow S.

Equivalently, it is enough to prove a fourth/second-chaos bound for the
cross-residue matrix that makes point evaluation at `t=0` continuous after
the exact model subtraction. Ordinary pair correlation, diagonal KLM and
GRH do not provide that bound.

Two recent short-height results do not yet supply this step. Banks--Loftus,
*Unshared zeros of Dirichlet L-functions* (arXiv:2607.22930), obtain a
one-zero twisted discrete moment in windows
`Delta>=T exp(-C sqrt(log T))`; the conductor is fixed before the height
limit, and the statistic is linear rather than the parity-differenced
covariance. Bober--Ge--Milinovich, *Biases in gaps between zeros of Dirichlet
L-functions* (arXiv:2610.31744), show that a thin Gauss-selected family can
have an arithmetic `T^(3/4)` mean of its Hardy `Z`-function. That result is a
warning against replacing the parity difference by an unqualified random
matrix independence assumption; the exact Gauss/root-number contractions
must remain in the model.

## 6. Result

The KLM framework does reach the terminal mode only after two operations not
present in its published scalar theorem: cross two different residue probes
and average along `b=-a`. The prime-side head is then exactly Goldbach. This
identifies a genuine route and also explains why the existing diagonal
theorem cannot finish it. The remaining obstacle is no longer an unspecified
choice among many mathematical disciplines; it is the anti-diagonal,
height-localized, model-centered covariance law above.

`verify_parity_cross_residue_klm.py` checks `(PAD)`, the prime-side support
identity and the positive-semidefinite diagonal ambiguity for tested even
cyclic unit groups.
