# Multiplier-Averaged Kloosterman Barrier

## 1. Why the next apparent estimate must be tested

The non-abelian completion polytope loses `|C|^(1/2)` when the multiplier
`c` is summed after applying a bilinear Kloosterman theorem.  A tempting
repair is a mean-square estimate in `c`.  This note shows that no uniform
power improvement over the natural large-sieve scale is possible for
arbitrary coefficients.

## 2. Exact point-mass second moment

For a prime `q`, write

`S(a,b;q)=sum_(x in F_q^*)e((a x+b bar(x))/q)`.        `(MK1)`

Take the shortest possible coefficient vectors, supported at `m=h=1`.
The multiplier family is then `S(c,1;q)`, `c in F_q^*`. Expanding the square
and summing `c` first gives

`sum_(c in F_q^*)|S(c,1;q)|^2`

`=sum_(x,y in F_q^*)e(bar(x)-bar(y))`

` *sum_(c in F_q^*)e(c(x-y)/q)`.                      `(MK2)`

The inner sum is `q-1` for `x=y` and `-1` otherwise. Also

`|sum_(x in F_q^*)e(bar(x)/q)|^2=1`.                 `(MK3)`

Since the diagonal contribution to the double sum in `(MK3)` is `q-1`,
the off-diagonal contribution is `2-q`. Therefore

`sum_(c in F_q^*)|S(c,1;q)|^2=q^2-q-1`.              `(MK4)`

The same identity holds for `S(cm,h;q)` whenever `m,h` are units, by
rescaling `c` and the Kloosterman variable.

## 3. Sharpness for a multiplier operator

Let

`A_q(alpha,v)(c)=sum_(m,h)alpha_m v_h S(cm,h;q)`.     `(MK5)`

For `alpha=delta_1`, `v=delta_1`, equation `(MK4)` gives

`||A_q(alpha,v)||_(l2(c))=sqrt(q^2-q-1) asymp q`.    `(MK6)`

Thus a proposed arbitrary-coefficient estimate

`||A_q(alpha,v)||_2<=q^(1-omega)||alpha||_2||v||_2`  `(MK7)`

is false for every fixed `omega>0`.

Dual sharpness is equally explicit. Set

`gamma_c=conjugate(S(c,1;q))`.                        `(MK8)`

Then

`sum_c gamma_c S(c,1;q)=q^2-q-1`,                    `(MK9)`

while `||gamma||_2=sqrt(q^2-q-1)`. The multiplier
functional has its natural size `asymp q||gamma||_2`; it has no conductor
power saving.

## 4. Tensor and Euclidean consequences

Tensor copies of the point-mass witness multiply both sides of `(MK9)`.
Taking a Strassen root returns the same one-copy ratio. OpenAI Euclidean
routing can organize multiplier fibers, but a positive price cannot reject
the aligned vector `(MK8)`.

This is the multiplier analogue of reciprocal-Fourier flatness. It rules
out a coefficient-free `(MANA)` theorem.

## 5. Correct remaining input

Any multiplier-averaged theorem useful for Ratios must exclude the witness
`(MK8)` by using the actual outer coefficients.  A viable statement has to
retain at least one of:

1. the Mobius coefficients from the reciprocal Dirichlet polynomials;
2. product-factor restrictions before residues are grouped;
3. Mellin smoothness tying the multiplier to the other variables;
4. exact diagonal/swapped subtraction before the multiplier norm is taken.

Call such an input the **coefficient-sensitive multiplier average**
`(CSMA-R)`. The remaining route is therefore

`(CSMA-R) -> remove kappa/2 loss in selected blocks`

`-> (NAA-R) -> (PCA-R) -> projected slow S`.          `(MK10)`

The abstract non-abelian large sieve is already sharp; the missing saving
must come from arithmetic coefficient structure.

## 6. Verification

`verify_multiplier_averaged_kloosterman_barrier.py` checks `(MK2)--(MK9)`
for prime moduli, multiplier rescaling, the aligned dual witness and tensor
powers.
