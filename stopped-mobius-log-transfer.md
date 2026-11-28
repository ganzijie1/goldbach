# Exact Stopped Transfer of the Mobius--Log Weights

## 1. Insert the stopped partition into `Lambda=-mu*log`

The exact divisor expansion is

`G(N)=sum_(d,e,m,l>=1;dm+e l=N)
       mu(d)mu(e)log(d)log(e)`.                          `(1.1)`

The Mobius factors force `d,e` to be squarefree.  Let `W(d,a)` be the
aggregate stopped-path probability of extracting the product `a` from `d`.
Then

`sum_(a|d)W(d,a)=1`,                                    `(1.2)`

`mu(d)=sum_(a|d)W(d,a)mu(a)mu(d/a)`.                   `(1.3)`

Insert (1.3) on both sides of (1.1), write `d=au`, `e=bv`, and then set
`M=um`, `L=vl`.  Define

`A_a(M)=sum_(u|M;(a,u)=1)
 W(au,a)mu(u)log(au)`,                                  `(1.4)`

where the summand is zero unless `au` is squarefree.  Direct rearrangement
gives the exact identity

`G(N)=sum_(a,b>=1)mu(a)mu(b)
       sum_(M,L>=1;aM+bL=N) A_a(M)A_b(L)`.              `(SMT)`

No truncation or asymptotic estimate has entered.

More generally, let `Phi(x,y)` take values in any normed vector space.  All
sums are finite, so the same rearrangement gives

`sum_(d,e,m,l;dm+el=N)
 mu(d)mu(e)log(d)log(e) Phi(dm,el)`

`=sum_(a,b,M,L;aM+bL=N)
 mu(a)mu(b)A_a(M)A_b(L) Phi(aM,bL)`.                    `(SMT-Phi)`

This weighted form is exact because the endpoint identities
`dm=aM`, `el=bL` survive the change of variables.

## 2. Separate the selected and unselected prime parts

For a fixed `M`, write

`M=M_P M_0`,                                            `(2.1)`

where every prime factor of `M_P` lies in the stopped supply `P_N` and
`(M_0,product_(p in P_N)p)=1`.  Decompose a divisor `u|M` as `u=cv`, with
`c|M_P` and `v|M_0`.

The stopped law for extracting `a` from `au=acv` depends only on the
`P_N`-part `ac`; primes in `v` are never available to the extraction.
Therefore

`W(acv,a)=W(ac,a)`.                                     `(2.2)`

Use the exact divisor identities

`sum_(v|q)mu(v)=1_(q=1)`,

`sum_(v|q)mu(v)log v=-Lambda(q)`.                       `(2.3)`

Define the stopped coefficients

`B_a(M_P)=sum_(c|M_P;(a,c)=1)mu(c)W(ac,a)`,             `(2.4)`

`C_a(M_P)=sum_(c|M_P;(a,c)=1)
           mu(c)W(ac,a)log(ac)`.                        `(2.5)`

Then (1.4) becomes the exact formula

`A_a(M)=1_(M_0=1) C_a(M_P)
        -Lambda(M_0) B_a(M_P)`.                         `(2.6)`

Thus the apparently arbitrary cofactor weight is supported only when the
`P_N`-free part of `M` is either `1` or a prime power.  The von Mangoldt
weight reappears exactly; it is not an error term.

## 3. Failure leaves reconstruct the unsieved prime channel

If `a<D` is a failure leaf, it is the **entire** `P_N`-part of the original
outer divisor.  Consequently

`W(ac,a)=0` for c>1`, `W(a,a)=1`.                       `(3.1)`

Equations (2.4)--(2.6) reduce to

`B_a(M_P)=1`,                                           `(3.2)`

`C_a(M_P)=log(a)`,                                      `(3.3)`

and hence

`A_a(M)=log(a)1_(M_0=1)-Lambda(M_0)`.                  `(3.4)`

In particular, for the leaf `a=1`,

`A_1(M)=-Lambda(M_0)`.                                  `(3.5)`

The failure--failure term `a=b=1` in `(SMT)` is therefore exactly

`sum_(M+L=N) Lambda(M_0)Lambda(L_0)`.                   `(3.6)`

This contains the principal Goldbach contribution from primes outside the
supply, together with copies lifted by arbitrary `P_N`-parts of `M,L`.
Those lifted copies cancel only after the success and mixed classes are
recombined. The failure channel's von-Mangoldt mass is not negligible.

## 4. Successful extracted coefficients

For a successful leaf,

`D<=a<=sqrt(N)`.                                        `(4.1)`

Whenever `aM+bL=N` has a successful pair `(a,b)`, every prime factor of
`a,b` avoids `N`, so

`(a,b)=1`, `ab<=N`.                                     `(4.2)`

This is the safe sub-hyperbolic/hyperbolic geometry obtained in the stopped
tree.  The residual weights are the one-sided functions (2.4)--(2.6), and
all remaining supply-prime dependence is isolated in `M_P,L_P`.

Crude bounds are

`|B_a(M_P)|<=tau(M_P)`,

`|C_a(M_P)|<=tau(M_P)log N`,                            `(4.3)`

but using these by absolute value loses the required cancellation.  Their
priority representation and harmonic domination instead expose the
equality-pattern/rank structure proved in the other stopped-network notes.

The divisor aggregation in this successful branch can in fact be collapsed
exactly before taking absolute values. `priority-mobius-collapse.md` proves

`B_a(M_P)=Pr(V_a,J=empty)`,

`C_a(M_P)=log(a)Pr(V_a,J=empty)
 -sum_q log(q)Pr(V_a,J={q})`.

Thus `|B_a|<=1`, `|C_a|<=log N`, and at most one unresolved prime label
survives in each priority state. The former arbitrary divisor synthesis is
therefore removed for successful leaves; failure leaves and their joint
model recombination remain unchanged.

The priority probabilities are explicit. If `r=omega(a)`, `s` is the number
of remaining supply-prime divisors of `M_P`, and
`h_D(a)=#{p|a:a/p<D}`, then

`B_a=h_D(a)/(r+s)`,

`C_a=h_D(a)log(a)/(r+s)
 -1_(s>=1)h_D(a)sum_(q in R)log(q)/[(r+s)(r+s-1)]`.

Thus even the one-label state averages to a scalar count/log multiplier, and
the zero-label successful coefficient gains `O(1/s)` for large residual
prime occupancy.

## 5. Exact decomposition of the remaining work

Identity `(SMT)` splits into four classes.

1. **success--success:** both extracted coefficients lie in
   `[D,sqrt(N)]`; there is no super-hyperbolic geometry, and the
   DFI/GRH connectors plus rank/occupancy modules are applicable;
2. **success--failure** and **failure--success:** Type-I-like mixed channels
   with one extracted coefficient and one von Mangoldt weight on the
   `P_N`-free part;
3. **failure--failure:** the rough-prime/lifted fixed-total convolution
   (3.6).

The third class proves that sparse stopping failure for bounded Liouville
weights cannot close the weighted Goldbach operator.  Any complete proof
must obtain cancellation for (3.6) jointly with the mixed/success classes
after subtracting the local-density model, or show that a further
centered-prime iteration controls it without recreating the same class.

## 6. Consequence for the spectral program

The stopped tree is not a circular proof device: it rigorously moves the
successful Mobius outer variables into a determinant-free, connector-ready
range.  But (2.6) also gives an exact parity certificate.  The unsieved
von-Mangoldt channel survives in the failure leaves and is precisely where
the `D_N+K_N` connected high-trace estimate is still needed.

Therefore the current endpoint is no longer an unspecified weighted
transfer.  It is the sum of:

1. a success-network forest-to-connector estimate; and
2. a centered high-trace estimate for the rough-prime/lifted Goldbach
   channel (3.6), recombined with the mixed terms uniformly in every even
   `N`.

Neither follows from Dirichlet GRH alone or from an ordinary tensor-spectrum
identity.  Proving the second is the residual binary parity-breaking step.

## 7. Exact Goldbach--Hankel operator transfer

Use the feature vectors `a_t` from `goldbach-hankel-compression.md` and take

`Phi(x,y)=1_((xy,N)=1) a_x tensor a_y`.                 `(7.1)`

Then `(SMT-Phi)` gives the atomic part of the critical operator exactly as

`H_N^atom
 =sum_(a,b,M,L;aM+bL=N)
   mu(a)mu(b)A_a(M)A_b(L)
   1_((aMbL,N)=1) a_(aM) tensor a_(bL)`.                `(7.2)`

The failure--failure `a=b=1` block is

`H_N^(00)
 =sum_(M+L=N)
   Lambda(M_0)Lambda(L_0)
   1_((ML,N)=1) a_M tensor a_L`.                        `(7.3)`

The signs are positive because `A_1=-Lambda` on each side.  The complete
critical operator remains

`H_N^G=H_N^atom
       -S(N) int_0^N a_t tensor a_(N-t) dt`.             `(7.4)`

Equations (7.2)--(7.4) are an operator identity, not merely equality of its
constant test vector.  They expose the precise rough-prime reflected Hankel
block that must cancel jointly with the success/mixed blocks and the
continuous singular-series model.

## 8. Rough-channel mean inflation

Define the rough-lift weight

`Lambda_P(n)=Lambda(n_0)`,                              `(8.1)`

where `n=n_P n_0` is the unique decomposition into its full `P_N`-part and
its `P_N`-free part.  For `Re(s)>1`, unique factorization gives

`sum_(n>=1) Lambda_P(n)n^(-s)
 =product_(p in P_N)(1-p^(-s))^(-1)
  sum_(q notin P_N,k>=1)(log q)q^(-ks)`                 `(8.2)`

`=product_(p in P_N)(1-p^(-s))^(-1)
 [-zeta'(s)/zeta(s)
  -sum_(p in P_N)log p/(p^s-1)]`.                       `(8.3)`

The bracket has residue `1` at `s=1`, while the Euler factor in front is

`product_(p in P_N)(1-1/p)^(-1)
 =(1+o(1)) log Z/log Y`.                                `(8.4)`

For the stopped supply this is of order

`log N/log log N`.                                      `(8.5)`

For a fixed supply `P_N` followed by the limit in the summation cutoff, this
is a much larger one-sided mean than that of `Lambda`. The success
corrections in `(SMT)` carry the opposite Euler-model mean, and their
cancellation reconstructs the original residue.

Here the supply itself grows with `N`, so (8.4) alone does not give the
partial sum at `x=N`. The separate smooth-number calculation in
`rough-channel-finite-scale-mean.md` proves the required uniform result:

`sum_(n<=N)Lambda_P(n)
 ~exp(-gamma)c_P N`.                                    `(8.6)`

Thus the finite-scale mean is genuinely inflated by order
`log N/log log N`, not only in the fixed-supply residue model.

Consequently the Euler model cannot be assigned only to the failure block,
and a proof cannot discard the mixed/success means before checking their
joint cancellation. The rough, mixed, and success terms must remain inside
one connected centered trace. This is the operator form of the parity
terminal left by the stopped sieve.
