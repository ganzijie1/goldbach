# Centered Rough/Success Decomposition

## 1. Finite-scale normalization

For the stopped supply `P=P_N`, put

`c_P=product_(p in P)(1-1/p)^(-1)`,                    `(1.1)`

`Lambda_P(n)=Lambda(n_(P^c))`,                          `(1.2)`

where `n_(P^c)` is the `P`-free part of `n`.  Define

`R_P(n)=exp(gamma)c_P^(-1)Lambda_P(n)`,                 `(1.3)`

`D_P(n)=Lambda(n)-R_P(n)`.                              `(1.4)`

The Dickman calculation in `rough-channel-finite-scale-mean.md` gives, for
every fixed `eta>0`, uniformly for `eta<=theta<=1`,

`sum_(n<=theta N) R_P(n)=theta N+o(N)`,                 `(1.5)`

and the prime number theorem then gives

`sum_(n<=theta N) D_P(n)=o(N)`.                         `(1.6)`

Uniformity follows because
`log(theta N/Z)/log Z->1` uniformly on that compact theta interval, while
the limiting Dickman law has no atom at `1`.

Thus `(R_P,D_P)` is the finite-scale mean-one/mean-zero reorganization that
the unnormalized stopped classes lacked.

## 2. Exact relation to stopped Mobius weights

The one-sided stopped identity is

`Lambda(M)=-sum_a mu(a)A_a(M)`.                         `(2.1)`

Since `A_1(M)=-Lambda_P(M)`,

`Lambda(M)=Lambda_P(M)-sum_(a!=1)mu(a)A_a(M)`.          `(2.2)`

Consequently

`D_P(M)
 =(1-exp(gamma)/c_P)Lambda_P(M)
  -sum_(a!=1)mu(a)A_a(M)`.                              `(2.3)`

Equation (2.3) proves that the cancellation between the inflated failure
mean and the mixed/success means is internal to the single mean-zero weight
`D_P`.  It must be retained before any norm or absolute-value estimate.

## 3. Exact four-channel endpoint identity

For every `1<=n<N`,

`Lambda(n)Lambda(N-n)
 =R_P(n)R_P(N-n)
  +R_P(n)D_P(N-n)
  +D_P(n)R_P(N-n)
  +D_P(n)D_P(N-n)`.                                    `(3.1)`

Insert the endpoint feature

`Phi_N(n)=1_((n(N-n),N)=1)a_n tensor a_(N-n)`.          `(3.2)`

The atomic Goldbach--Hankel operator therefore decomposes exactly into

`H_N^atom=H_N^(RR)+H_N^(RD)+H_N^(DR)+H_N^(DD)`,         `(3.3)`

with the obvious endpoint weights.  Unlike the original stopped
failure/success split, each `D` leg has zero macroscopic one-sided mean.

## 4. Local main factor for the rough leg

At a supply prime `p`, multiplication by arbitrary powers of `p` is carried
by the `P`-smooth factor and does not change `Lambda_P(n)`.  The normalized
rough weight therefore has no prime-avoidance condition at `p`.  At primes
outside `P`, it retains the ordinary von Mangoldt local condition.

The natural reflected local-density product for the `RR` channel is thus

`S_(P^c)(N)=product_(p notin P)sigma_p(N)`,              `(4.1)`

where `sigma_p(N)` is the exact local factor in
`reflection-local-covariance-spectrum.md`.  Since every `p in P` avoids
`N`,

`sigma_p(N)=p(p-2)/(p-1)^2=1-1/(p-1)^2`.               `(4.2)`

Hence

`S_(P^c)(N)/S(N)
 =product_(p in P)sigma_p(N)^(-1)
 =1+O(sum_(p>Y)1/p^2)
 =1+O(1/(Y log Y))`.                                   `(4.3)`

Removing the stopped supply changes the Goldbach singular series only by
`o(1)`, even though it changes the one-sided mean by `c_P` before
normalization.

## 5. Centered rough operator

Define

`K_N^(RR)
 =sum_(n<N)R_P(n)R_P(N-n)Phi_N(n)
  -S_(P^c)(N) int_0^N a_t tensor a_(N-t)dt`.            `(5.1)`

The residual critical block can be written as

`H_N^G=K_N^(RR)+K_N^(mix)+E_N^(model)`,                 `(5.2)`

where `K_N^(mix)` is the exact sum of the `RD,DR,DD` atomic channels plus
the corresponding difference of local models.

The continuous feature operator is uniformly trace class. Indeed, direct
integration in the Li--Liu measure gives

`||a_t||^2
 <<t^(-1-2alpha_N)+t^(-1-2beta)`.                      `(5.3)`

Therefore

`int_0^N ||a_t|| ||a_(N-t)||dt`

is bounded by a fixed sum of Beta integrals

`N^(-gamma-delta)
 B(1/2-gamma,1/2-delta)`,                               `(5.4)`

with `gamma,delta in {alpha_N,beta}`. Since
`alpha_N->0` and `beta=1/8<1/2`, this is `O(1)` uniformly for large `N`.
Combining this trace-norm bound with (4.3) gives

`||E_N^(model)||=o(S(N))`                               `(5.5)`

and justifies the model replacement in (5.2).

Equation (5.2) is a bookkeeping identity once the local model difference is
assigned; it does not assert bounds for the first two terms.

## 6. Refined sufficient theorem

The critical block would follow from the two estimates

`||K_N^(RR)||=o(S(N))`,                                 `(RRG)`

`||K_N^(mix)||=o(S(N))`.                                `(RSD)`

The existing stopped modules are directed at `(RSD)`:

- `D_P` has the exact success/mixed representation (2.3);
- nondegenerate prime constraints have the determinant-free rank saving;
- low-rank patterns have the bipartite forest code;
- singleton defects satisfy the reflected witness trichotomy;
- balanced successful coefficients admit the DFI connector.

The irreducible binary problem is now `(RRG)`: an every-even-`N`, centered
high-trace estimate for a mean-one rough prime weight whose local singular
series differs from `S(N)` by only `o(1)`.

There is an important exact qualification. Pointwise support
diagonalization gives

`U=R_P+D_P=Lambda`, `V=R_P-a_P Lambda`.

Thus `(RRG)` and `(RSD)` are useful coupled bookkeeping targets, but their
sum reconstructs the original prime channel after all lifted rough endpoints
cancel. The mixed target is not an independent perturbative error: taking
its norm separately pays the `a_P^(-1/2)` stopping cost, while recombining it
returns the centered Goldbach--Hankel operator. See
`mixed-channel-support-diagonalization.md`.

## 7. What this gains and what it does not

The decomposition removes the false strategy of estimating inflated stopped
classes separately. It also isolates a mean-zero correction channel to which
OpenAI-style centered-prime trace technology can be applied without losing
the main density.

It does not prove `(RRG)` or the required joint `(RRG)+(RSD)` cancellation.
The rough weight still contains the genuine
large-prime pairs `q+(N-q)=N` in its `P`-free core. Proving `(RRG)` remains a
binary parity-breaking theorem, now with explicit normalization and local
model.
