# Even-cosine correction to the low-mode character lift

## 1. The parity point that must not be skipped

Let `nu_N` be the centered split measure on `[0,1]`, let
`F_N(u)=nu_N([0,u])`, and assume the exact reflection symmetry used in the
path reduction.  The surviving Dirichlet-path coefficient is

`int_0^1 F_N(u)sin(2pi m u)du`.

Integration by parts, including the endpoint term, gives

`int_0^1 F_N(u)sin(2pi m u)du`

`=1/(2pi m)int_0^1[cos(2pi m u)-1]dnu_N(u)`.          `(ECC1)`

Thus the sine is a basis function for the cumulative path.  The test applied
to the original arithmetic measure is the even function `cos(2pi m u)-1`.
The two must not be assigned the same Dirichlet-character parity.

## 2. Exact character identity

For `(n,N)=1`, put

`c_m(chi;N)=sum_(a in U_N)e(ma/N)conjugate(chi(a))`.

Changing `a` to `-a` proves

`c_(-m)(chi;N)=chi(-1)c_m(chi;N)`.                   `(ECC2)`

Consequently the cosine projection selects even characters:

`cos(2pi mn/N)`

`=1/phi(N) sum_(chi even mod N)c_m(chi;N)chi(n)`.     `(ECC3)`

Since `c_0(chi;N)=phi(N)` for the principal character and is zero otherwise,
the actual path-measure test is

`cos(2pi mn/N)-1`

`=1/phi(N) sum_(chi even mod N)d_m(chi;N)chi(n)`,     `(ECC4)`

where

`d_m(chi;N)=c_m(chi;N)-c_0(chi;N)`.

The principal component in `(ECC4)` is exactly the terminal-mass component;
the nonprincipal part is the nonzero smooth mode.  Therefore a proof may
separate the already explicit terminal mode and then estimate the
nonprincipal even-character vector, but it may not replace that vector by
the odd-character sine vector.

## 3. Prime-modulus root-number form

Let `q` be an odd prime.  Every nonprincipal character modulo `q` is
primitive.  For an even nonprincipal character define

`epsilon(chi)=tau(chi)/sqrt(q)`.

Then, for `m!=0 mod q`,

`c_m(chi;q)=sqrt(q)chi(m)epsilon(conjugate(chi))`.    `(ECC5)`

Even-character orthogonality gives the two exact syntheses

`sum_(chi even)c_m(chi;q)chi(n)=(q-1)cos(2pi mn/q)`, `(ECC6)`

`sum_(chi even nonprincipal)c_m(chi;q)chi(n)`

`=(q-1)cos(2pi mn/q)+1`.                             `(ECC7)`

For the centered coefficients, the principal term is `d_m(chi_0;q)=-q`,
and `(ECC7)` plus this term gives `(q-1)(cos(2pi mn/q)-1)` exactly.

## 4. Corrected KLM prime polynomial

Inserting the full centered vector `d_m/sqrt(phi(N))` into the leading KLM
explicit-formula term produces, on integers coprime to `N`, the polynomial

`g_m(n)=cos(2pi mn/N)-1`,                             `(ECC8)`

not `sin(2pi mn/N)`.  At `x=N`, its diagonal constant is

`D_m=3/4+int_1^infinity[cos(2pi m u)-1]^2u^(-3)du`,  `(ECC9)`

because

`int_0^1 u[cos(2pi m u)-1]^2du=3/4`.

Montgomery--Vaughan and the weighted prime number theorem therefore give the
same large-height scale as before, with `D_m` replacing the sine constant.
This evaluates an uncentered positive diagonal.  It does not prove the
model-centered fixed-height decay required by `(LC4)`.

Alternatively, after the terminal mode is controlled separately, one may
remove the principal character and use the even nonprincipal cosine vector.
Its prime-modulus synthesis is `(ECC7)` and the extra constant is lower by a
factor `q` in amplitude.  The cosine-only diagonal constant is

`C_m^cos=1/4+int_1^infinity cos^2(2pi m u)u^(-3)du`. `(ECC10)`

## 5. Status of the old odd/sine calculation

The identity

`sum_(chi odd)c_m(chi;N)chi(n)`

`=i phi(N)sin(2pi mn/N)`

and its root-number-twisted KLM mean square remain valid mathematical
statements.  They concern the odd quadrature of the raw split measure.  A
reflection-symmetric Goldbach split measure annihilates that quadrature
exactly, while `(ECC1)` shows that the path coefficient uses the even
quadrature.  The odd/sine theorem is therefore an auxiliary side theorem,
not a connector to `(LC4)`.

## 6. Consequence

The corrected nonzero-mode research target is an even-character,
model-centered, fixed-window KLM law for `d_m=c_m-c_0`, uniformly for
`1<=m<=polylog(N)`, together with the terminal parity-difference law.  GRH
and the available long-height mean value still do not supply that theorem.

`verify_gauss_root_number_connector.py` checks `(ECC2)--(ECC7)`, the centered
cosine-minus-one synthesis, and the retained odd/sine identities for every
odd prime through 127.
