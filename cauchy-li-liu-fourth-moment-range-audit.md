# Cauchy Bridge versus the Li--Liu Fourth Moment

## 1. Published input

Li and Liu prove under `(Q_Theta)`, hence under Dirichlet GRH, that for one
fixed smooth Gevrey weight

`sum_n |R_(+,minor)(n;X)|^2
 =int_minor |S_w(alpha)|^4 d alpha
 <<X^(5/2)(log X)^100`.                               `(1.1)`

Their theorem is an unweighted energy over all additive targets.  It does
not state a restriction estimate for the subsequence `n=qN`, an
endpoint-cutoff estimate, or equality of its major coefficient with the
complete Li--Liu operator model.

Primary source:

- H. Li and Z. Liu, *Fourth moments of prime exponential sums and exceptional
  sets for sums and differences of primes*, Theorem 1 and equation (2):
  https://arxiv.org/abs/2610.26756

## 2. An optimistic fixed-modulus import

To test only the numerical scale, grant three facts not contained in (1.1):

1. exact matching of the major term with `D_N+K_N`;
2. uniform distribution of the coefficient energy among residue classes,
   giving the full `1/N` sampling gain;
3. no additional loss from endpoint cutoffs or the split coordinate.

Then for the sampled targets `qN` in a factor-two block,

`sum_(q asymp X/N)|R_(+,minor)(qN;X)|^2
 <<X^(5/2)(log X)^100/N`.                             `(2.1)`

The central Hardy pair feature at scale `X` has norm `asymp X^(-1)`, so the
normalized row source satisfies

`||r||_2^2<<X^(1/2)(log X)^100/N`.                    `(2.2)`

There are `R asymp X/N` target rows.  The deterministic Cauchy estimate
`(CT-L2)` therefore gives

`price_X
 <<sqrt(R log(2R)) ||r||_2`

` <<X^(3/4)N^(-1)(log X)^50 sqrt(log(2X/N))`.          `(CLL)`

This is an upper bound obtainable from the published fourth-moment scale
after deliberately favorable extra assumptions.  It is not a lower bound
for the true residual.

## 3. The exact exponent boundary

Put `X=N^j` and ignore logarithms.  The power in `(CLL)` is

`N^(3j/4-1)`.                                         `(3.1)`

It tends to zero only for `j<4/3`.  It is constant at `j=4/3` and grows for
every `j>4/3`.  In particular it grows throughout every integer block
`j>=2` in the finite window.

Without the unproved `1/N` sampling gain, (1.1) gives instead

`price_X<<X^(3/4)N^(-1/2)(log X)^O(1)`,               `(3.2)`

which is already too large at `X=N`.

Thus the critical Cauchy graph strictly improves the nearest-neighbor
transport loss, but the exponent `5/2` in the available fourth moment is
still too weak for full slow S.  The improvement moves the optimistic
range boundary to `X=N^(4/3-o(1))`; it does not reach the finite-window
scales `N^(A log log N)`.

## 4. What strength would be enough

Suppose a model-matched fixed-progression theorem had the form

`sum_(q asymp X/N)|R_circ(qN;X)|^2
 <<X^(2+eta)/N`                                       `(4.1)`

for the full target coefficient, with the corresponding vector-valued
endpoint-cutoff statement for split cells.  After the `X^(-1)` Hardy pair
normalization, `(CT-L2)` gives

`price_X<<X^((1+eta)/2)N^(-1)(log X)^(1/2)`.          `(4.2)`

For a fixed power block `X=N^j`, this tends to zero when

`j(1+eta)<2`.                                         `(4.3)`

No fixed `eta>=0` reaches all `j=O(log log N)`.  Full finite-window closure
therefore still needs one of:

1. scale-decaying normalized coefficient energy, stronger than a fixed
   power law in `X`;
2. cancellation across blocks/targets beyond the worst-case spectral-gap
   use in `(CT-L2)`;
3. the phase-sensitive connected route `(FFM)/(PCB-RE)`.

This explains why the Cauchy bridge is a useful reduction rather than a
complete import of the additive fourth moment.

## 5. Verification

`verify_cauchy_li_liu_range_audit.py` checks all exponent conversions, the
`j=4/3` boundary, and the generalized condition `(4.3)` with exact rational
arithmetic.
