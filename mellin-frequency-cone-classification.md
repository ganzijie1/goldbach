# Mellin-Frequency Cone Classification

## 1. The two endpoint phase

On a central Goldbach line write `n=Nu`, `0<delta<=u<=1-delta`, and consider
the Mellin phase

`Phi_(xi,zeta)(u)=xi log u+zeta log(1-u)`.              `(1.1)`

The harmless constant `(xi+zeta)log N` has been removed. Its derivatives are

`Phi'(u)=xi/u-zeta/(1-u)`,                             `(1.2)`

`Phi''(u)=-xi/u^2-zeta/(1-u)^2`.                       `(1.3)`

## 2. Same-sign cone

If `xi zeta>0`, a stationary point exists precisely when

`u_0=xi/(xi+zeta)`                                    `(2.1)`

lies in the support. At that point

`Phi''(u_0)=-(xi+zeta)^3/(xi zeta)`.                   `(2.2)`

Thus the continuous beta-model integral has the usual stationary-phase size
`O((|xi|+|zeta|)^(-1/2))` in the balanced same-sign cone. This is the Mellin
region in which the parity functional-equation factors do not have their
worst opposite-height growth.

## 3. Opposite-sign cone

If `xi zeta<0`, then (1.2) has no zero and

`|Phi'(u)|=|xi|/u+|zeta|/(1-u)
 >=|xi|+|zeta|`.                                      `(3.1)`

In the original integer variable, the derivative is at least
`(|xi|+|zeta|)/N`. For every fixed smooth central weight `w`, repeated
integration by parts therefore gives

`int_0^1 w(u)exp(iPhi_(xi,zeta)(u))du
 <<_(w,A)(1+|xi|+|zeta|)^(-A)`                        `(3.2)`

for every fixed `A>0`.

This proves rapid decay of the **continuous beta model** in exactly the cone
where parity inversion has its exponential-height difficulty.

## 4. The discrete arithmetic transform

The corresponding prime transform is

`G_N(xi,zeta;w)=sum_(n=1)^(N-1)
 Lambda(n)Lambda(N-n)w(n/N)n^(i xi)(N-n)^(i zeta)`.    `(4.1)`

Nonstationarity of the smooth phase does not by itself imply cancellation in
(4.1). The coefficients form an atomic, highly sparse positive measure;
partial summation would require a Goldbach discrepancy estimate on moving
subintervals, which is already binary-prime-strength. Sieve upper bounds
control total variation but cannot force cancellation between successive
phase arcs.

Define the opposite-cone Mellin Goldbach cancellation statement `(OMGC)` by

`G_N(xi,zeta;w)-S(N)N int_0^1
 w(u)u^(i xi)(1-u)^(i zeta)du
 =o_w(N S(N))`                                        `(OMGC)`

uniformly for `xi zeta<0` and
`C log N<=|xi|+|zeta|<=N^C`, with a summable quantitative decay in the
frequency. A dyadic product-weight version is required for the higher
targets and difference lines.

## 5. Connection to the Hardy--Mellin frontier

The Volterra isometry supplies endpoint Mellin amplitudes with multiplier
`(1+gamma-i xi)^(-1)`. Therefore:

1. a direct odd/parity-projected Ratios estimate controls the low-frequency
   box `|xi|,|zeta|<=C log N` without a dimension loss;
2. `(OMGC)` controls the opposite-sign high-frequency cone, where the
   continuous model already has rapid nonstationary decay;
3. the same-sign high-frequency cone retains a stationary point and needs a
   separate centered stationary-phase/ratios estimate.

This is a strict refinement of the undivided high-frequency remainder
`(ZHF)`. It shows that the parity-exponential and high-frequency problems are
geometrically aligned in the opposite cone, but it does not claim that GRH
proves the required discrete cancellation.

## 6. Existing connectors remove every marked branch

The oscillatory endpoint factor in (4.1) has modulus one. The clean
prime-weighted rough connector permits an arbitrary bounded physical endpoint
multiplier `h(x)`, and the all-scale Popoviciu connector is uniform in its
outer coefficient sequences. Consequently the Mellin phase does not weaken
any branch in which the stopped/Vaughan expansion has already exposed:

1. a clean internal prime leaf;
2. a full or truncated two-divisor Popoviciu matrix;
3. a resolved shared label covered by the heavy--light closure.

Those branches retain their proved contraction uniformly in `xi,zeta`.
The priority--Mobius collapse shows that the only branch without such a
marked connector is the zero-label failure/mixed state. Algebraic
recombination there restores the original `a=b=1` coefficient
`Lambda(n)Lambda(N-n)`.

Therefore `(OMGC)` need not be postulated for the entire divisor expansion.
Its irreducible content is the unmarked original two-prime kernel, with the
continuous model retained jointly. This is the same arithmetic core as
`(FFM)/(PCB-RE)`, now restricted to the opposite-sign high-Mellin cone.

## 7. Literature boundary

Classical prime exponential-sum estimates control one von Mangoldt sum with
an additive phase. Binary Goldbach exceptional-set theorems average the
target. Neither gives the every-`N`, two-von-Mangoldt transform (4.1)
uniformly in its two Mellin frequencies. No audited source supplies `(OMGC)`.
