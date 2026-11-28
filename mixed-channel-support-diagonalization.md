# Mixed-Channel Support Diagonalization

## 1. Exact pointwise weights

Write every integer uniquely as `n=n_P n_0`, where `n_P` is the full part
supported on the supply `P`, and put

`J_P(n)=1_(n_P=1)`,

`Lambda_P(n)=Lambda(n_0)`,

`Pi_P(n)=sum_(p in P,k>=1)(log p)1_(n=p^k)`.            `(1.1)`

Then, pointwise on all positive integers,

`Lambda=Lambda_P J_P+Pi_P`,                             `(1.2)`

`R_P=a_P Lambda_P`,

`D_P=Lambda-R_P
    =Lambda_P(J_P-a_P)+Pi_P`.                           `(1.3)`

In particular, if `n=rq^k`, where `r` is the full `P`-part and `q` lies
outside `P`, then

`R_P(n)=a_P log q`,

`D_P(n)=(1_(r=1)-a_P)log q`.                           `(1.4)`

Thus `R_P+D_P=0` on every lifted rough prime power with `r>1`, while
`R_P+D_P=log q` when `r=1`.

## 2. Channel rotation

The natural support-diagonal coordinates are

`U=R_P+D_P=Lambda`,                                    `(2.1)`

`V=(1-a_P)R_P-a_P D_P=R_P-a_P Lambda`.                 `(2.2)`

The inverse change of variables is

`R_P=a_P U+V`,

`D_P=(1-a_P)U-V`.                                      `(2.3)`

Using (1.2),

`V=a_P Lambda_P(1-J_P)-a_P Pi_P`.                      `(2.4)`

Consequently `U` is exactly the original von Mangoldt channel, whereas `V`
is supported on lifted rough prime powers and supply prime powers; on an
ordinary prime outside `P`, `V=0`.

This diagonalizes the pointwise cancellation hidden by the four formal
products `RR,RD,DR,DD`.

## 3. Exact binary recombination

For every pair of endpoints `x,y`,

`R_P(x)R_P(y)+R_P(x)D_P(y)
 +D_P(x)R_P(y)+D_P(x)D_P(y)
 =Lambda(x)Lambda(y)`.                                 `(3.1)`

On the nonsupply rough-prime sector, all terms with a lifted smooth factor
`r>1` or `s>1` cancel pointwise. The only surviving nonsupply sector is
`r=s=1`, namely the original binary prime/power convolution.

Therefore the mixed block cannot be bounded by taking norms of its four
atomic channels separately. Such a bound destroys precisely the
cancellation which removes all lifted copies and reconstructs the hard
Goldbach core.

## 4. Quantified norm obstruction

Relative to the mean-one rough coordinate, the correction multiplier is

`D_P/R_P=(J_P-a_P)/a_P`                                `(4.1)`

away from supply prime powers. At `r=1` its magnitude is

`(1-a_P)/a_P=a_P^(-1)-1`,                              `(4.2)`

while at `r>1` it is exactly `1`. Since

`a_P=(log log N/log N)^(1+o(1))`,                      `(4.3)`

the prime endpoint amplifies a separated correction estimate by
`(log N/log log N)^(1+o(1))`. This is the pointwise form of the
`a_P^(-1/2)` quadratic stopping cost.

The channel rotation (2.1)--(2.4) shows that no bounded change of basis can
both isolate the original prime support and make the `U` component small:
`U` is exactly `Lambda`. Any proof of the joint `U` block after subtracting
the continuous singular-series model is therefore a proof of the original
centered binary Goldbach operator estimate.

## 5. Consequence for the spectral route

The resolved-label and clean rough connectors control the `V` geometry and
the uncombined `R_P` geometry. They do not, by themselves, prove cancellation
in the `U=Lambda` channel. The remaining theorem cannot be stated honestly
as merely a bounded stopped synthesis: after exact recombination it contains

`sum_(x+y=N)Lambda(x)Lambda(y)a_x tensor a_y
 -S(N)int_0^N a_t tensor a_(N-t)dt`.                   `(5.1)`

This is the projected Goldbach--Hankel operator itself, up to the already
negligible endpoint and prime-power pieces.

Hence a successful continuation must add genuine centered binary input:
a uniform dispersion/circle-method estimate, a high-trace theorem which
uses the Hardy Gram smoothing without separating (5.1), or an equivalent
two-weight commutator estimate. Rearranging the stopped rough/mixed channels
alone cannot close slow S.

