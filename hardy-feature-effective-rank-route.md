# Hardy-Feature Effective-Rank Route

## 1. A deterministic coherence-to-rank lemma

Let `u_1,...,u_m` be unit vectors in a Hilbert space with

`|<u_i,u_j>|>=c>0`                                    `(1.1)`

for all `i,j`, and let `a_i>=0`. For the positive covariance

`Gamma=sum_i a_i u_i tensor u_i`,

testing on any fixed `u_j` gives

`||Gamma||>=<Gamma u_j,u_j>
             >=c^2 sum_i a_i=c^2 Tr(Gamma)`.

Therefore

`r_eff(Gamma)=Tr(Gamma)/||Gamma||<=c^(-2)`.            `(CER)`

For pair features `u_i tensor v_j`, if both factor families have coherence
at least `c`, the pair coherence is at least `c^2`, hence

`r_eff(Gamma_pair)<=c^(-4)`.                          `(1.2)`

This is dimension-free and permits arbitrary nonnegative feature weights.

## 2. Application to one Hardy endpoint box

The exact normalized Hardy Gram kernel on a factor-two endpoint box has
positive correlations bounded below by `c=0.42`; see
`lattice-model-coherence-audit.md` and
`verify_hardy_dyadic_coherence.py`. Consequently

`r_eff(Gamma_Hardy)<=0.42^(-2)<5.67`,

`r_eff(Gamma_Hardy_pair)<=0.42^(-4)<32.2`.             `(2.1)`

Direct diagonalization of the exact kernel on grids of 16--512 points gives
single-feature effective rank approximately `1.26--1.32` as `N` and the grid
vary, while the stable rank is approximately `1.55--1.68`. The analytic
bound `(2.1)` is deliberately conservative.

Thus the raw number `R` of target/split cells is not the intrinsic geometric
dimension of one normalized Hardy box. This is the positive counterpart of
the dimension-free feature Dirichlet energy in the graph bridge.

## 3. Why this does not yet prove covariance concentration

The character vectors `w_chi` are oscillatory linear combinations of Hardy
features. Positive coherence of the individual features does not prevent
complex arithmetic coefficients from canceling the leading coherent mode
and populating many smaller modes. Hence `(CER)` applies to the positive
geometric covariance, not automatically to the exact centered
character/prime covariance.

A random-matrix route would need a comparison such as

`c_0 Gamma_b <=Sigma_b<=C_0 Gamma_b`                  `(HFC)`

in Loewner order for the exact block population covariance `Sigma_b` and a
positive Hardy geometric covariance `Gamma_b`, with uniform constants. Then

`r_eff(Sigma_b)<=C r_eff(Gamma_b)=O(1)`,

and generic sample-covariance rates would pay `phi(N)^(-1/2)` rather than
`sqrt(X/N^2)`.

But `(HFC)` is itself an arithmetic phase-allocation theorem: it must retain
odd-character reflection and the exact `D_N+K_N` model. No audited source
proves it. Applying effective-rank concentration without this comparison
would assume away the zero-label covariance.

There is a sharp abstract warning. In `C^(m+1)`, take

`u_i=sqrt(c)e_0+sqrt(1-c)e_i`, `1<=i<=m`.              `(3.1)`

Then `<u_i,u_j>=c` for `i!=j`, and the raw positive covariance has effective
rank bounded by `1/c`. But subtracting the common coherent component leaves

`u_i-sqrt(c)e_0=sqrt(1-c)e_i`,

whose covariance has effective rank exactly `m`. Thus removing only the
leading coherent/model mode can restore the full cell dimension. The exact
`D_N+K_N` subtraction must match the entire population covariance, not merely
its largest eigenvector, before a low-effective-rank concentration theorem
is applicable.

## 4. Consequence for route selection

The sample-covariance aspect-ratio barrier is not a geometric no-go for the
actual Hardy feature field. It gives a dichotomy:

1. if arithmetic phases preserve the coherent Hardy population covariance,
   the effective-rank route `(HFC)+(ERC)` may bypass target hyperuniformity;
2. if phases spread energy across the full target space, the `X/N^2` barrier
   returns and `(TGL)/(PCB-RE)` is necessary.

The next useful theorem is therefore not another abstract matrix
concentration inequality. It is the fixed-modulus full-model comparison
`(HFC)` plus a remainder-spectrum estimate, or an explicit spectrum of the
parity-twisted Hardy covariance after `D_N+K_N` is removed.

The exact odd-character factorization sharpens this conclusion. Characters
are a complete Fourier basis and
`A_N=2V_NP_-V_N^*`; they are not independent covariance samples. Effective
rank can still control the compressed Gram operator
`2P_-V_N^*V_NP_-`, but no `phi(N)^(-1/2)` rate follows without a deterministic
arithmetic approximation theorem `(DFG)`.
