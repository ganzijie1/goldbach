# Dyadic Campanato Criterion for the Fixed Commutator

## 1. Fixed dyadic shells

Work with the fixed weights from `(SC9)--(SC10)`:

`r(u)=exp(-2)u^(-3)`, `s(u)=exp(-2)(1-u)^(-3)`

on `0<u<=1/2`. Put

`I_k=(2^(-k-2),2^(-k-1)]`, `k>=0`,

`R_k=int_(I_k)r(u)du`, `S_k=int_(I_k)s(u)du`.

Direct integration and `1<=(1-u)^(-3)<=8` give

`R_k=6exp(-2)2^(2k)`,

`S_k<=2exp(-2)2^(-k)`.                               `(DC1)`

Let `T_G` be the fixed Volterra commutator

`(T_Gf)(u)=int_0^u[G(u)-G(v)]f(v)s(v)dv`.             `(DC2)`

## 2. Pairwise Campanato energies

For `ell>=k`, define

`Omega_(k,ell)^2=(R_kS_ell)^(-1)
 int_(I_k)int_(I_ell)|G(u)-G(v)|^2r(u)s(v)dvdu`.      `(DC3)`

For `ell=k`, the full rectangle in `(DC3)` is used; it majorizes the
triangular part `v<u` appearing in `(DC2)`. Let

`epsilon(G)=sup_(ell>=k) 2^(k/2)Omega_(k,ell)`.       `(DC4)`

This is a one-sided, weighted, critical `1/2`-Campanato seminorm. It is
well-defined for step paths: unlike a pointwise Holder seminorm, it averages
over positive-measure shell pairs and does not diverge at every arithmetic
jump.

## 3. Dimension-free block theorem

Decompose both Hilbert spaces over the shells and let `T_(k,ell)` be the
block from `L2(I_ell,s)` to `L2(I_k,r)`. Volterra support gives
`T_(k,ell)=0` for `ell<k`, apart from null boundaries. Its Hilbert--Schmidt
norm satisfies

`||T_(k,ell)||<=sqrt(R_kS_ell)Omega_(k,ell)`.          `(DC5)`

Equations `(DC1)` and `(DC4)` imply

`||T_(k,ell)||
 <=sqrt(12)exp(-2)epsilon(G)2^(-(ell-k)/2)`.           `(DC6)`

The scalar block-majorant matrix in `(DC6)` has both row and column sums at
most

`sqrt(12)exp(-2)epsilon(G)/(1-2^(-1/2))`.

The block-Schur theorem therefore proves

`||T_G||<=C_DC epsilon(G)`,                            `(DC7)`

`C_DC=sqrt(12)exp(-2)/(1-2^(-1/2))`.

The constant is independent of the number of active shells. Hence the
moving cutoff `eta_N` creates no `sqrt(log N)` or `log N` loss.

## 4. Arithmetic form

For the normalized central path

`G_N(u)=g_N^central(Nu)/(N^2S(N))`,

the difference in `(DC3)` is exactly

`G_N(u)-G_N(v)
 =[N^2S(N)]^(-1)int_(Nv,Nu]
 sqrt(t(N-t))d sigma_N^central(t)`.                   `(DC8)`

Consequently the scalar estimate

`sup_(ell>=k) 2^k Omega_(k,ell)(G_N)^2=o(1)`          `(DC-G)`

implies `(SC-G)`, then `(VC-G)`. Together with `(TW-G)`, it proves projected
slow S.

`(DC-G)` is an explicit fixed-target interval-discrepancy square theorem.
After expanding the square it is a four-von-Mangoldt correlation, but it has
three advantages over `(VE-SCALAR)`:

1. only cross-half commutator blocks occur;
2. the required normalization is the sharp critical `2^(-k/2)` scale;
3. separated shells automatically acquire summable
   `2^(-(ell-k)/2)` decay during deterministic assembly.

## 5. OpenAI/Strassen interpretation

Each `T_(k,ell)` is an order-two Hilbert tensor. Its Schatten-2 contractive
price is exactly the square of the integral in `(DC3)`. The OpenAI Euclidean
routing layer may place the shell labels and assemble already proved block
prices; `(DC6)` shows that the resulting scalar routing matrix has summable
off-diagonal decay. Ordinary Strassen points still cannot prove `(DC-G)`,
because it is an absolute amplitude estimate. The legitimate division is

`arithmetic shell energy (DC-G) -> contractive Euclidean block prices`

`-> dimension-free block-Schur assembly -> (VC-G)`.

## 6. Verification

`verify_dyadic_campanato_commutator.py` checks:

- the exact shell masses and bounds `(DC1)`;
- the block Hilbert--Schmidt identities `(DC3)--(DC5)`;
- the critical geometric decay `(DC6)`;
- the block-Schur estimate `(DC7)` on random step paths;
- constant, alternating, ramp, concentrated-jump and multiscale paths.
