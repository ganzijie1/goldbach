# Exterior/Fermionic Spectrum Audit

## Motivation

The bosonic symmetric-power hierarchy keeps repeated singular directions and
therefore pays an effective-rank factor.  The natural complementary idea is
to antisymmetrize the copies.  In quantum language this is the fermionic
sector; in matrix theory it is the compound matrix or exterior power; in
algebraic geometry it is the determinant line and its lower Plucker
coordinates.

For a finite matrix `A` with singular values
`s_1>=...>=s_r>=0`, Cauchy--Binet gives

`||wedge^m A||_op = s_1...s_m`,

`||wedge^m A||_HS^2 = e_m(s_1^2,...,s_r^2)`.

Thus antisymmetrization removes all repeated-index replica diagrams exactly.
This makes it attractive for the distinct-label prime estimates already
available in the research package.

## Exact obstruction

No sector `m>=2` controls `||A||_op` on its own.  The rank-one family

`A_M=diag(M,0,...,0)`

has operator norm `M` but `wedge^m A_M=0` for every `m>=2`.  This is not a
normalization issue: fermionic exclusion is designed to erase repeated
directions, and a top singular spike is precisely one repeated direction.

The determinant generating function packages all sectors,

`det(I+t A^*A)=sum_(m=0)^r t^m ||wedge^m A||_HS^2`.

It does imply

`||A||_op^2 <= (det(I+tA^*A)-1)/t`,

but the right side contains the degree-one coefficient `||A||_HS^2`.
Bounding it at the desired scale is at least the existing four-prime energy
target, while dropping degree one reintroduces the rank-one counterexample.
The generating function is multiplicative under direct sums but not a new
Kronecker-multiplicative Strassen point.

## Useful dichotomy

The exterior square is still informative if the leading direction is not
isolated.  If `s_2>=eta s_1`, then

`s_1 <= (||wedge^2 A||_op/eta)^(1/2)`.

More generally, with `tau=(sum_(j>=2)s_j^2)^(1/2)/s_1`,

`e_2(s^2) >= s_1^4 tau^2`,

so

`s_1 <= e_2(s^2)^(1/4)/sqrt(tau)`.

This creates a rigorous two-branch proof strategy for the centered
Goldbach--Hankel operator:

1. a fermionic four-prime determinant estimate handles sections with a
   quantitatively nontrivial spectral tail;
2. a separate rigidity theorem must rule out, classify, or directly bound a
   nearly rank-one centered Goldbach--Hankel residual.

The first branch benefits from antisymmetry because repeated prime-feature
labels cancel.  The second branch is unavoidable; exterior powers alone say
nothing about it.  Neither GRH nor the current singular-series subtraction
supplies the needed quantitative no-rank-one theorem.

## Finite-section diagnostic

`explore_hankel_compression.py` now accepts `--exterior m ...`.  It reports

`E_m(A)=e_m(s_1^2,...,s_r^2)^(1/(2m))`

and the Frobenius tail ratio

`tau_F=sqrt(||A||_HS^2-||A||_op^2)/||A||_op`.

These values do not upper-bound the operator norm without a tail hypothesis;
they measure whether the rank-one escape is numerically active.  The exact
identities, determinant generating law, and arbitrary rank-one escape are
checked by `verify_exterior_fermionic_spectrum.py`.

At 120 nodes and cutoff 18 the centered sections give:

| N | `tau_F` | `E_2/op` | `E_3/op` | `E_2/(op sqrt(tau_F))` |
|---:|---:|---:|---:|---:|
| 1,000 | 1.2200 | 1.2457 | 1.0355 | 1.1278 |
| 10,000 | 0.5498 | 0.7635 | 0.5849 | 1.0297 |
| 100,000 | 0.6876 | 0.8673 | 0.6848 | 1.0459 |

The last column is the rigorous finite-matrix dichotomy bound once the
observed tail ratio is inserted.  It is close to one and shows no sampled
rank-one collapse.  Quadrature and truncation are not enclosed, so this is
only route selection evidence.

## Verdict

Fermionic projection is not a proof of the spectral hypothesis.  It does
identify a narrower new target: combine an antisymmetric four-prime minor
bound with quantitative low-rank rigidity for the centered reflected Hardy
kernel.  This is structurally different from simply asking for ever higher
positive trace moments, but it still requires new arithmetic information.
