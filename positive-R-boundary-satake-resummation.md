# Positive-R Boundary Satake Resummation

## 1. The radial series left by the boundary shell

In the sector

`v(R)=m>=1`, `v(alpha)=-1`,

the moving-lattice cutoff selects one residue and the complete unit sum
vanishes unless the two residue characters `nu` and `theta` are principal.
In the surviving case,
`positive-R-negative-alpha-diagonalization.md` leaves

`(q-1)^2 xi(-1)xi(r) W_sigma(diag(varpi^m,1))`,       `(PRSR1)`

where `r=c_11/b_12`.  The factor `xi(r)` is a unitary Mellin-label
translation.  The only apparently infinite part is the sequence in `m`.

From the complete scalar ledger, put

`a=mu_1+2s-lambda`.                                   `(PRSR2)`

The `R`-dependent Tate weight is

`theta(R)|R|^a d^xR`.                                 `(PRSR3)`

Since the unit restriction of `theta` is principal in the surviving
channel, write `z=theta(varpi)p^(-a)`.  Apart from the fixed unit-shell Haar
factor, the radial multiplier is

`S_p(z)=sum_(m>=1)z^m W_sigma(diag(varpi^m,1))`.       `(PRSR4)`

## 2. Exact Casselman--Shalika sum

Let `gamma_1,gamma_2` be the unitary Satake parameters of the unramified
`GL_2` representation `sigma`, and normalize `W_sigma(1)=1`.  Then

`W_sigma(diag(varpi^m,1))`

` =p^(-m/2)h_m(gamma_1,gamma_2)`, `m>=0`.             `(PRSR5)`

The generating function of complete symmetric polynomials gives

`sum_(m>=0)z^m W_sigma(diag(varpi^m,1))`

` =1/[(1-p^(-1/2)gamma_1z)(1-p^(-1/2)gamma_2z)]`.    `(PRSR6)`

Therefore

`S_p(z)=L_p(1/2+a,sigma tensor theta)-1`,             `(PRSR7)`

with the usual convention that the unramified twist has Satake values
`gamma_i theta(varpi)`.  Equation `(PRSR7)` is an exact identity, not an
estimate or a formal assignment to a residue.

## 3. No wrapper power

On the unitary central line `Re(a)=0`, `|z|=1`.  Hence

`|1+S_p(z)|<=(1-p^(-1/2))^(-2)`,

`|1+S_p(z)|>=(1+p^(-1/2))^(-2)`.                     `(PRSR8)`

The same bounds apply to the inverse multiplier.  A fixed number of such
factors at each prime contributes only divisor complexity over a squarefree
conductor:

`prod_(p|U)(1-p^(-1/2))^(-O(1))=U^o(1)`.             `(PRSR9)`

After natural Gram whitening the scalar multiplier in `(PRSR7)` has zero
power cost, while `xi(r)` is a norm-one permutation of character labels.
Thus the positive-`R`, negative-alpha Satake boundary cannot consume the
`H^14` wrapper budget or create a second dense crossing matrix.

## 4. Exact scope

This closes the infinite radial-size issue isolated in
`positive-R-boundary-satake-channel.md`.  It does not by itself identify
the fixed Haar/Jacobi scalar with a particular Yang or BHKM residue.  The
remaining equality problem is finite and diagonal:

1. carry the factor `(q-1)^2 xi(-1)` with the source Haar normalization;
2. compose the label translation `chi -> chi bar(xi)` with the BFW block;
3. assign `L_p(1/2+a,sigma tensor theta)-1` to the regular outside factor
   or to the residue-compression identity.

The integral-alpha nonresonant radial wrappers are also diagonal, while
their only shifted pieces are the two finite resonances already classified.
Their exact scalar normalization is still part of the local distribution
dictionary.  No full wrapper or projected spectral hypothesis is claimed.

## 5. Source and verification

The only analytic input is the unramified `GL_2` Casselman--Shalika formula
and the generating function for complete symmetric polynomials.  The
`R`-weight `(PRSR3)` is the exact ledger in
`yang-jacquet-character-ledger.md` after central-beta normalization.

`verify_positive_R_boundary_satake_resummation.py` checks the Whittaker
generating identity for random unitary Satake parameters, finite-truncation
convergence, the uniform bounds, squarefree subpower ledger and unitarity of
the character-label modulation.
