# Function-Field Monodromy Transfer Audit

## 1. Two different function-field regimes

There are two relevant but inequivalent Chowla regimes over `F_q[T]`.

In the large-field, fixed-degree regime, Carmon--Rudnick prove for fixed
degree `n` and fixed correlation order that

`|sum_(F monic, deg F=n) prod_i mu(F+alpha_i)^(epsilon_i)|`

`  <<_(r,n) q^(n-1/2)`.                              `(FFM1)`

Writing `N=q^n`, the normalized saving is only

`q^(-1/2)=N^(-1/(2n))`.                              `(FFM2)`

The theorem takes `q->infinity` with `n` fixed.  It is not a
fixed-`q`, growing-degree estimate uniform in `n`.

In the fixed-field, growing-degree regime, Sawin--Shusterman prove, under
their explicit lower bound on `q`, a linear-forms estimate

`sum_(g monic, deg g=d) prod_(i=1)^r mu(a_i+gM_i)`

`  << |M_d|^(1-beta/p)`, `0<beta<1/2`,               `(FFM3)`

where `p` is the characteristic.  This gives genuine power cancellation
with large uniformity in the shifts, but its exponent satisfies

`beta/p<1/(2p)<=1/6`                                 `(FFM4)`

in odd characteristic.

## 2. Why the published pointwise bounds do not give the form factor

For a fixed shift `a`, let

`C_N(a)=sum_(deg f=d)mu(f)mu(f+a)`, `N=q^d`.          `(FFM5)`

Applying `(FFM3)` pointwise gives

`|C_N(a)|^2 << N^(2-2beta/p)`.                       `(FFM6)`

The random-scale second moment requires an average square of order `N` per
shift, up to `N^epsilon`.  A pointwise route through `(FFM6)` would require
`beta/p>=1/2-epsilon/2`, incompatible with `(FFM4)`.

Likewise, `(FFM1)` has saving `N^(-1/(2n))`; as degree grows, this is not a
uniform power of `N`.  Neither theorem, as stated, proves the
Fejer-weighted growing-shift second moment analogous to `(MAQE)`.

This does not rule out a stronger joint family argument.  It rules out
squaring the available one-shift estimates.

## 3. The positive-characteristic mechanism

The fixed-`q` proof uses a structure unavailable over the integers.  In
characteristic `p`, write a polynomial as

`f=r+s^p`.                                           `(FFM7)`

Then `(s^p)'=0`, so `f'=r'`.  Pellet's discriminant formula expresses the
Möbius sign of a squarefree polynomial through a quadratic character of its
discriminant.  With `r` fixed, Sawin--Shusterman turn

`s -> mu(r+s^p)`

into, essentially, an additively shifted quadratic Dirichlet character in
`s`.  Products of Möbius shifts become short character sums.  Their
geometric estimate uses character sheaves, simple-normal-crossings
divisors, vanishing cycles and Deligne weights.

There is no integer analogue of `(s^p)'=0` that partitions all integers
into fibers on which the Möbius sign becomes one fixed quadratic character.
Assumed Dirichlet GRH controls each already-constructed character sum; it
does not construct this characteristic-`p` reduction.

## 4. The transferable research target

The transferable part is the family geometry, not the literal derivative
identity.  For the parallelogram system one would want a sheaf- or
trace-function-like object whose parameter space includes `(n,m,a)` and
whose connected part has large geometric monodromy.  A direct family trace
bound should target

`sum_(a<A)(A-a)sum_(n,m generic)`

`mu(n)mu(n+a)mu(m)mu(m+a) << A^2N^(1+epsilon)`.      `(FFM8)`

In a function-field model, this calls for square-root cancellation in the
two base variables after collision strata are removed, uniformly over the
shift family and growing degree.  The required inputs are:

1. a joint monodromy theorem for the four translated Möbius factors;
2. conductor and Betti-number bounds uniform in degree and shift degree;
3. explicit removal of the three collision divisors; and
4. a number-field replacement for Frobenius equidistribution, such as a
   relative trace formula with the same family-level orthogonality.

The current function-field papers provide evidence for this architecture
but not a transfer theorem to integers.

## 5. Sources and verification

Primary sources:

- D. Carmon and Z. Rudnick, *The autocorrelation of the Mobius function and
  Chowla's conjecture for the rational function field*, arXiv:1205.1599,
  `https://arxiv.org/abs/1205.1599`.
- W. Sawin and M. Shusterman, *On the Chowla and twin primes conjectures
  over F_q[T]*, arXiv:1808.04001,
  `https://arxiv.org/abs/1808.04001`.

`verify_function_field_monodromy_transfer.py` checks the exponent
conversions and the pointwise-to-second-moment deficit exactly.
