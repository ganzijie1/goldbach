# Prime-Modulus Additive Kernel: Exact Identity, Circularity, and the Revised Attack

## 1. Purpose

The candidate Mobius--Estermann kernel from
`fixed-conductor-2over2-breakthrough.md` can be evaluated exactly at prime
modulus. The calculation is decisive: analytic continuation of that kernel by
itself is not a new route to the `2/2` ratios formula. It is a finite Fourier
change of basis of the ratios themselves.

This note proves the exact identity, records the resulting no-go statement, and
replaces the circular proposal by a linked-coefficient restricted-angle problem.
No Li--Liu spectral hypothesis is used.

## 2. The coefficient and additive kernels

Let `q` be prime, let `e(x)=exp(2 pi i x)`, and put

`g_z(n)=sum_(d|n) mu(d)d^z`.

For `Re w>1` and `Re(w-z)>1`, define

`A_chi(w,z)=sum_(n>=1) g_z(n)chi(n)n^(-w)`

and

`F_z(w;r/q)=sum_(n>=1) g_z(n)e(rn/q)n^(-w)`.                  `(2.1)`

Euler products give the exact identity

`A_chi(w,z)=L(w,chi)/L(w-z,chi)`.                             `(2.2)`

For a character modulo `q`, write

`tau(bar chi)=sum_(x=1)^(q-1) bar chi(x)e(x/q)`.

All nonprincipal characters modulo a prime are primitive.

## 3. Exact prime-modulus decomposition

Let `chi_0` be the principal character. For every nonzero `r mod q`,

`F_z(w;r/q)=C_q(w,z)`

` + 1/(q-1) sum_(chi != chi_0) tau(bar chi)chi(r)`

`                         * L(w,chi)/L(w-z,chi)`,              `(3.1)`

where

`C_q(w,z)=zeta(w)/[zeta(w-z)(1-q^(z-w))]`

`          * ((q^(1-w)-1)/(q-1)-q^(z-w))`.                   `(3.2)`

### Proof

Put `a_n=g_z(n)n^(-w)` and split the additive series into residue classes.
For a nonprincipal character,

`sum_(r=1)^(q-1) bar chi(r) F_z(w;r/q)`

`   =tau(bar chi) sum_(n>=1) a_n chi(n)`

`   =tau(bar chi) L(w,chi)/L(w-z,chi)`.                       `(3.3)`

The character Fourier inversion on the nonzero residue classes gives (3.1)
apart from the principal correction. The contribution from multiples of `q`
is

`A_0=zeta(w)/zeta(w-z)`

`       * (q^(-w)-q^(z-w))/(1-q^(z-w))`.                     `(3.4)`

The principal transform is

`A_(chi_0)=zeta(w)(1-q^(-w))`

`             /[zeta(w-z)(1-q^(z-w))]`.                      `(3.5)`

Thus `C_q=A_0-A_(chi_0)/(q-1)`, which simplifies to (3.2).

## 4. Bilinear Parseval returns the full ratio

Define the centered kernel

`F_z^circ(w;r/q)=F_z(w;r/q)-C_q(w,z)`.                        `(4.1)`

For two pairs `(a,z_1)` and `(b,z_2)`, Gauss sum orthogonality gives

`sum_(chi != chi_0) A_chi(a,z_1) A_(bar chi)(b,z_2)`

` = (q-1)/q sum_(r=1)^(q-1)`

`       F_(z_1)^circ(a;r/q) F_(z_2)^circ(b;-r/q)`.            `(4.2)`

Indeed, only the pair `psi=bar chi` survives the sum over `r`, and

`tau(bar chi)tau(chi)=chi(-1)q`.

Taking `z_1=a-s` and `z_2=b-t`, the left side of (4.2) is exactly

`sum_(chi mod q)^* L(a,chi)L(b,bar chi)`

`                    /[L(s,chi)L(t,bar chi)]`.                `(4.3)`

Therefore (4.2) is not an estimate. It is an exact unitary recoding of the
prime-conductor `2/2` ratio family.

## 5. No-go result for the original kernel proposal

The following program is circular:

1. continue `F_z` by rewriting its Mobius sum in residue classes;
2. bound the resulting reciprocal Dirichlet functions character by character;
3. apply additive Parseval to recover a ratios asymptotic.

Step 1 produces (3.1), and Step 3 inverts the same finite Fourier transform by
(4.2). No cancellation beyond the desired ratios estimate has entered.

Lerch or Hurwitz functional equations remain useful for transforming individual
dyadic pieces, but they cannot supply the power saving unless one proves a new
bilinear estimate after the diagonal and swapped polar modes have been removed.

This corrects the claim that a completed Mobius--Estermann kernel could close
the problem by meromorphic continuation alone.

## 6. The revised non-circular target

The numerator and inverse coefficients must first be linked. For a smooth
dyadic weight, form

`C_(X;a,s)(r)=sum_(n~X, n=r mod q)`

`     n^(-a)prod_(p|n)(1-p^(a-s)) W(n/X)`.                    `(6.1)`

The exact local factor in (6.1) is lost if the numerator and Mobius variables
are estimated separately.

A coefficient-free operator gap cannot be true. The normalized Fourier and
reflection operators behind (4.2) have norm one, and aligned vectors attain
that norm. Removing finitely many polar directions does not create a uniform
gap on all of `l2`.

Let `C_(eta,T)` denote only the linked vectors (6.1) arising from the required
shift box, with both numerator functional-equation pieces assembled. The valid
target is a restricted principal-angle estimate:

`|<U,J_q V>-M_q(U,V)|`

`       << q^(1-delta+epsilon)(1+T)^B`,                       `(6.2)`

for `U,V in C_(eta,T)`, where `J_q` is the exact residue reflection and
`M_q` is the complete diagonal/swapped polar model. Here one absolute
`delta>0` must be independent of `eta`.

Equation (6.2) is still target-strength information, but it excludes the
known aligned counterexamples and preserves the arithmetic origin of the
vectors. In coefficient language it is the centered wraparound dispersion
`u-v=hq`, `h!=0`, from `linked-ratio-coefficient-compression.md`.

## 7. One-gap conductor-lowering strategy

The structural obstruction in a standard mollifier is that a truncation of
length `q^theta` only saves `theta eta`. To obtain a saving independent of
`eta`, all long inverse scales must be compressed before spending the fixed
modulus cancellation.

The proposed sequence is:

1. convolve each numerator with its reciprocal before dyadic decomposition;
2. retain both numerator functional-equation pieces and all bad Euler factors;
3. compress long ranges into the linked residue packets (6.1), using GRH only
   for coefficient-class square functions;
4. subtract the complete polar model before Cauchy--Schwarz;
5. apply Heath--Brown/Voronoi transformations only to centered wraparound;
6. use a coefficient-sensitive Bettin--Chandee or Kloosterman estimate on the
   unresolved unbalanced cone, rather than a false full operator norm bound;
7. assemble Mellin and dyadic pieces before spending the one fixed saving.

The key is spending the arithmetic saving only after linked compression.
Repeatedly paying a loss at each inverse length would again make the final
exponent depend on `eta`.


## 8. What current fixed-modulus results do and do not supply

Gao--Wu--Zhao prove a power-saving asymptotic for a mollified fourth moment at a
fixed general modulus with mollifier length `q^(1/22-epsilon)`. For the present
problem, that fixed length only gives an inverse-tail exponent at most
`eta/22`; it does not produce an eta-independent saving.

Blomer--Humphries--Khan--Milinovich obtain sharp upper bounds with a Dirichlet
polynomial of length `q^(1/4)`, but not the required asymptotic. Its direct tail
ledger is still only `eta/4`.

Milicevic--Qin--Wu prove power-saving bounds for general bilinear Kloosterman
forms modulo arbitrary `q`, including ranges below Polya--Vinogradov. Blomer--
Pascadi obtain a `q^(-1/32)` saving in the critical square-root range for every
modulus. Neither theorem proves (6.2): the full Mobius frequency vectors do not
automatically satisfy the needed interval or Fourier-concentration hypotheses,
and arbitrary aligned coefficients saturate the underlying norm.

The lift-frequency product-register refinement now combines two legal
Bettin--Chandee applications. With `S=x+y` and `gamma=|x-y|`, the local
unit/gcd-one cone is

`gamma<(4S-3)/22` for `3/4<S<=25/26`,

`gamma<(7S-6)/19` for `25/26<=S<=27/22`, and

`gamma<S/9` for `27/22<=S<=19/15`. On `y=1/2` this reaches
`alpha+2beta<13/12`, including `beta<1/12` on the first extreme boundary.
The remaining frontier is the more unbalanced cone, plus the global
zero/one-Type-I faces and exact main-term assembly.

Lau proves a power-saving asymptotic, with saving independent of `k`, for the
smoothed shifted convolution `d_k(n)d(n+h)` when
`|h|<X^(25/28-eta_0)`. Its determinant-equation and periodic-weight machinery
is relevant to a Heath--Brown expansion of (6.1). It does not directly cover
the linked coefficient `g_z(n)g_v(n+hq)`, the sparse shifts divisible by `q`,
or the near-maximal shifts in the unresolved cone.

## 9. Immediate falsifiable work packages

1. **Restricted-vector extraction.** Derive the two linked vectors (6.1) from
   both numerator functional equations and identify the complete polar model.
2. **Unbalanced-cone reduction.** Write the surviving region
   `|x-y|>=(4S-3)/22` as an explicit coefficient-sensitive fraction sum before
   any Cauchy step destroys the linked local factor.
3. **Determinant-theorem test.** Insert the finite Heath--Brown decomposition
   into Lau's periodic determinant framework and calculate exactly which
   `hq`-shift range survives its `25/28` limit.
4. **Global face assembly.** Join the zero/one-Type-I logarithmic-Mobius faces
   to the checkerboard remainder with the direct/swapped model subtracted once.
5. **Prime-power transfer.** Repeat the restricted-angle calculation with
   imprimitive local factors before attempting CRT gluing.

Failure of Work Package 2 means the current Kloosterman technology cannot see
the remaining coefficient class. Failure of Work Package 4 means a local
saving still does not imply the fixed-conductor `2/2` ratios remainder.

## 10. Computational verification

`verify_prime_kernel_identity.py` checks, using finite Dirichlet polynomials:

- the nonprincipal Fourier transform (3.3);
- reconstruction of the centered kernel (3.1);
- the bilinear Parseval loop (4.2);
- the Gauss product used in the normalization;
- zero-mean aligned vectors saturating the reflection norm.

Finite checks verify the algebraic identities, not the infinite analytic
continuation or the restricted-angle estimate (6.2).

## 11. Primary sources

- Gou, Wang, Xu, *Landau's problems through ratios of L-functions*:
  https://arxiv.org/abs/2611.18825
- Gao, Wu, Zhao, *The mollified fourth moment of Dirichlet L-functions*:
  https://arxiv.org/abs/2509.24690
- Blomer, Humphries, Khan, Milinovich, *Motohashi's fourth moment identity for
  non-archimedean test functions and applications*:
  https://arxiv.org/abs/1902.07042
- Milicevic, Qin, Wu, *Bilinear forms with Kloosterman sums and moments of
  twisted L-functions*: https://arxiv.org/abs/2511.07550
- Blomer, Pascadi, *Bilinear forms with Kloosterman sums via quadratic
  characters*: https://arxiv.org/abs/2607.24311
- Lau, *Smoothed Shifted Convolutions of Generalised Divisor Functions*:
  https://arxiv.org/abs/2509.07556
