# Gauss/root-number pair-correlation connector

## 1. Correct parity of the surviving path modes

The generic tomography example in `pair-correlation-polarization-gap.md` is
correct: diagonal residue tests do not control an arbitrary dense vector.
The Goldbach vectors have more structure, but the structure must be taken
after the cumulative path coefficient is integrated by parts.

For the centered split measure `nu_N`,

`int F_N(u)sin(2pi m u)du`

`=1/(2pi m)int[cos(2pi m u)-1]dnu_N(u)`.             `(GRC1)`

Thus the raw-measure mode in `(LC4)` is even.  The earlier identification
with the odd-character sine vector was a parity error; the exact correction
is recorded in `even-cosine-character-correction.md`.

## 2. Exact even-character collapse

For

`c_m(chi;N)=sum_(a in U_N)e(ma/N)conjugate(chi(a))`,

one has `c_(-m)(chi)=chi(-1)c_m(chi)`.  Therefore

`cos(2pi mn/N)-1`

`=1/phi(N)sum_(chi even)[c_m(chi)-c_0(chi)]chi(n)`.  `(GRC2)`

The coefficient `c_0` vanishes off the principal character and equals
`phi(N)` on it.  Hence `(GRC2)` splits the mode into:

1. a principal component, which is exactly the terminal-mass channel;
2. a nonprincipal even-character component, which is the genuine nonzero
   smooth mode.

This is why controlling the terminal mode separately permits a root-number
argument for the remaining component, but an odd-character argument does
not.

## 3. Prime-modulus root-number form

Let `q` be an odd prime and let `chi` be even and nonprincipal.  Put

`epsilon(chi)=tau(chi)/sqrt(q)`.

Then `|epsilon(chi)|=1` and

`c_m(chi)=sqrt(q)chi(m)epsilon(conjugate(chi))`.      `(GRC3)`

Even-character orthogonality gives

`sum_(chi even)c_m(chi)chi(n)=(q-1)cos(2pi mn/q)`,   `(GRC4)`

and, after deleting the principal character,

`sum_(chi even nonprincipal)c_m(chi)chi(n)`

`=(q-1)cos(2pi mn/q)+1`.                             `(GRC5)`

The principal centered coefficient is `c_m(chi_0)-c_0(chi_0)=-q`, so
`(GRC5)` reconstructs `(q-1)(cos(2pi mn/q)-1)` after that explicit term is
restored.

Each nonprincipal low mode is therefore one even root-number-twisted scalar
character vector.  No `O(K^2)` cross-mode polarization is needed for the
sum of the individual mode energies in `(LC4)`.

## 4. Corrected pair-correlation target

The closest KLM-type target is now:

> Prove the two-sided zero estimate with the full centered weights
> `d_m(chi)=c_m(chi)-c_0(chi)`, or equivalently with the nonprincipal even
> root-number weights after the terminal component is separated, uniformly
> for `1<=m<=polylog(N)`, with exact fixed-target model subtraction.

Call this `(ERPC)`.  It differs from the previously stated `(RNPC)` in two
essential ways: the character parity is even, and the principal coefficient
cannot be discarded unless the terminal mode has already been controlled.

For composite `N`, the generalized Gauss formula in
`composite-conductor-gauss-layer-decomposition.md` remains valid.  It must be
restricted to the even conductor layers and combined with the principal
`c_0` term.  This changes the analytic KLM bookkeeping but not the conductor
decomposition itself.

## 5. What remains true about the odd connector

For odd characters one still has

`sum_(chi odd)c_m(chi)chi(n)=i phi(N)sin(2pi mn/N)`.

The associated root-number identity and large-height KLM mean square are
valid side results.  They describe the odd quadrature of the raw split
measure.  Reflection symmetry kills that quadrature, so it is not the
nonzero-mode component of `(LC4)`.

## 6. Status

The corrected connector narrows the nonzero-mode problem to one structured
even-character statistic per mode, plus the explicit terminal component.
The available KLM theorem does not contain these centered weights, and its
large-height mean square does not imply the fixed-window, model-centered
decay.  `(ERPC)` therefore remains open.

`verify_gauss_root_number_connector.py` checks the even/cosine identities,
the centered cosine-minus-one synthesis, the nonprincipal root-number form,
and the retained odd/sine side identities for all odd primes through 127.
