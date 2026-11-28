# OpenAI--Cauchy--Beckmann Tensor Interface

## 1. Exact two-leg factorization

Let `G=(V,E)` be an oriented finite graph, let `c_e>0`, and let a scalar
flow `F` have divergence `mu=BF`.  Let `K_v` be finite-rank operators and
put

`Delta_e K=K_(head(e))-K_(tail(e))`.                  `(1.1)`

Discrete integration by parts is the exact operator identity

`A(mu,K)=sum_v mu_vK_v=sum_e F_e Delta_eK`.           `(1.2)`

Define two Hilbert legs

`u_e=F_e/sqrt(c_e)`,

`v_e=sqrt(c_e) Delta_eK`,                              `(1.3)`

where the second leg lies in the Hilbert--Schmidt operator space, realified
when it is used as an OpenAI placement.  Then

`A(mu,K)=sum_e u_ev_e`,

`E(F)=sum_e|u_e|^2=sum_e|F_e|^2/c_e`,

`D_2(K)=sum_e||v_e||_HS^2
      =sum_ec_e||Delta_eK||_HS^2`.                    `(1.4)`

The contraction `ell_2(E) tensor ell_2(E;S_2)->S_2` has norm one, so

`||A(mu,K)||_op<=||A(mu,K)||_HS<=sqrt(E(F)D_2(K))`.   `(OCB1)`

This is the tensor form of the graph Beckmann inequality.  It retains the
complex phase of the flow until the last Hilbert contraction.

## 2. Exact tensor-product law

For two independent graph connectors, use product edge labels `(e,f)` and

`u_(e,f)=u_e^(1)u_f^(2)`,

`v_(e,f)=v_e^(1) tensor v_f^(2)`.                     `(2.1)`

Then

`A_12=A_1 tensor A_2`,

`E_12=E_1E_2`, `D_12=D_1D_2`.                         `(OCB2)`

Consequently the normalized connector

`A_tilde=A/sqrt(ED)`                                  `(2.2)`

is contractive in Hilbert--Schmidt norm and remains so under every tensor
power.  This is a genuine scale-sensitive multiplicative object in the
contractive tensor category.  It is not an ordinary Strassen spectral
point, because arbitrary local rescaling would erase the normalization.

For a two-site Crofton--Schatten placement at unit distance,

`H_2(A)=log Tr|A|^2=log||A||_HS^2`.                   `(2.3)`

Thus `(OCB1)` is equivalently

`H_2(A)<=log E+log D`,                                 `(OCB3)`

and `H_2(A_tilde)<=0`.  Tensor additivity of `H_2` agrees exactly with
`(OCB2)`.

## 3. OpenAI Hilbert placement realizes both quadratic prices

The isometry-invariant theorem in the OpenAI manuscript permits placements
in any real Hilbert space and prices a binary wire of bit rate `b` across
distance `d` by `bd`.

For the feature leg, place the two ends of edge `e` at the realified
Hilbert--Schmidt points `K_(tail(e))` and `K_(head(e))`.  Write

`d_e=||Delta_eK||_HS` and assign asymptotic bit rate

`b_e=c_ed_e`.                                         `(3.1)`

The product of these independent wires has OpenAI price

`sum_eb_ed_e=sum_ec_ed_e^2=D_2(K)`.                   `(OCB4)`

Arbitrary real rates are obtained exactly as asymptotic rates: in the
`n`th tensor power use `floor(nb_e)` binary wires and divide the price by
`n`.

For the source leg, put

`a_e=|F_e|/sqrt(c_e)`                                  `(3.2)`

and use a binary wire whose distance and bit rate are both `a_e`.  Its
asymptotic price is `a_e^2`, so the product price is exactly `E(F)`.

OpenAI homogeneity also realizes the Hilbert balancing identity

`sqrt(ED)=1/2 inf_(t>0)[tD+t^(-1)E]`.                 `(OCB5)`

Scale the feature placement by `t`, the source placement by `t^(-1)`, and
keep the rates in (3.1)--(3.2) fixed.  The combined wire price is the
quantity inside the brackets.  Hence the Cauchy--Beckmann price is an exact
balanced Euclidean routing price, not just an analogy with one.

## 4. Application to the critical Cauchy graph

For the long-range path of `critical-cauchy-transport-bridge.md`, take

`c_(ij)=|i-j|^(-2)`.                                   `(4.1)`

The normalized Hardy feature curve is `1/2`-Holder, so `(OCB4)` costs only
`O(log R)`.  The source price is precisely the critical negative norm

`inf_(BF=mu)E(F)=mu^*(L_R^C)^+mu
                 =||mu||_(C,-1/2)^2`.                `(4.2)`

Therefore `(C2H)` is exactly a row-summable family of balanced
OpenAI--Crofton contractive connectors.  Once the arithmetic source price
is small, OpenAI placement, exact descent and crossing can route the
connector through the finite-window tensor network without changing its
tensor-product exponent.

This supplies the previously missing formal compatibility between the
new `H^(-1/2)` route and the Euclidean tensor manuscript.

## 5. Why this still does not manufacture arithmetic decay

The source wire construction uses only `|F_e|`.  Two flows with identical
edge magnitudes have the same `E(F)` and the same ordinary OpenAI price but
can give opposite or zero outputs in (1.2).  For example, with
`v_1=v_2=v!=0`,

`u=(1,1)` gives `A=2v`, while `u=(1,-1)` gives `A=0`.  `(5.1)`

Ordinary Strassen/OpenAI spectral points identify every nonzero scalar
rescaling and cannot recover this phase.  The contractive factorization
retains the phase in the actual vector `u`, but its positive price gives
only the upper bound `(OCB1)`.  Proving that the Goldbach flow has small
`E(F)`, or that its phase makes (1.2) smaller than Cauchy--Schwarz, is still
the arithmetic content of `(C2H)/(FFM)/(PCB-RE)`.

The division of labor is now exact:

1. fixed-modulus arithmetic proves a small phase-sensitive source connector;
2. `(OCB1)--(OCB5)` convert it to a norm-sensitive Euclidean tensor price;
3. OpenAI/Strassen geometry propagates that price through products and
   routing without creating it.

## 6. Source scope

The OpenAI ingredients used here are Theorem `Isometry-invariant spectral
prices` in `build/hilbert.tex`, the binary-wire mean-width law, placement
homogeneity and tensor-product additivity.  The scale-sensitive inequality
`(OCB1)` and Crofton--Schatten interpretation are extensions proved in this
package; they are not claimed as statements of the ordinary manuscript.

## 7. Verification

`verify_openai_cauchy_beckmann_tensor_interface.py` checks integration by
parts on random complex graphs, the Hilbert--Schmidt and operator bounds,
tensor-product multiplicativity, normalized contractivity, asymptotic wire
rates, Euclidean balancing, and the phase-blindness example.
