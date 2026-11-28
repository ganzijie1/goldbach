# Arithmetic Diagrams for the Odd-Trace--Exterior Connector

## 1. Rank-one integral source

Write the exact critical compression as

`H=int x_t tensor y_t d sigma(t)`,                     `(1.1)`

where for Goldbach

`x_t=a_t`, `y_t=a_(N-t)`, `sigma=sigma_N`.

The reflection symmetry makes `H` self-adjoint.  Let

`K(s,t)=<a_s,a_t>`

be the explicit Hardy feature Gram kernel from
`goldbach-hankel-compression.md`.

## 2. The cubic terminal diagram

For rank-one operators,

`Tr[(x_1 tensor y_1)(x_2 tensor y_2)(x_3 tensor y_3)]
 =<y_1,x_2><y_2,x_3><y_3,x_1>`.

Therefore

`Tr(H^3)=int int int
 K(N-t,u)K(N-u,v)K(N-v,t)
 d sigma(t)d sigma(u)d sigma(v)`.                     `(C3D)`

This is the first signed closed cycle that sees a rank-one terminal mode.
It is cubic in the already centered binary Goldbach measure.  If
`sigma=mu_arith-mu_model`, expansion gives eight arithmetic/model branches
with signs `(-1)^(number of model choices)`.  Exact model agreement cancels
before an absolute value is taken.

On the prime side, `(C3D)` contains three binary residual factors, hence six
von Mangoldt factors before diagonal/model contractions.  It is not an
ordinary three-prime correlation.

## 3. The exterior four-residual diagram

The second exterior power has the exact integral representation

`wedge^2 H=1/2 int int
 (x_t wedge x_u) tensor (y_t wedge y_u)
 d sigma(t)d sigma(u)`.                               `(W2I)`

For two pairs define the Gram determinants

`D_x(t,u;s,v)
 =<x_t,x_s><x_u,x_v>-<x_t,x_v><x_u,x_s>`,

`D_y(t,u;s,v)
 =<y_t,y_s><y_u,y_v>-<y_t,y_v><y_u,y_s>`.

Taking the Hilbert--Schmidt square gives

`||wedge^2H||_HS^2
 =1/4 int int int int D_x(t,u;s,v)D_y(t,u;s,v)
 d sigma(t)d sigma(u)d sigma(s)d sigma(v)`.           `(E4D)`

For the reflected Goldbach features,

`D_x=det [[K(t,s),K(t,v)],[K(u,s),K(u,v)]]`,

and `D_y` is the same determinant with every variable reflected by
`r -> N-r`.

The determinants are the exact four-cycle/fermionic connectors.  Formula
`(E4D)` is quartic in the binary residual measure, so its raw prime expansion
has eight von Mangoldt factors.  Calling it a "four-prime" theorem would be
ambiguous; it is a four-residual or eight-prime-weight diagram.

## 4. Complete deterministic closure

Combining `(C3D)`, `(E4D)` and the cubic odd-trace connector proves:

If, for every sufficiently large even `N`,

`|C3D_N|=o(S(N)^3)`,                                  `(AT3)`

`E4D_N=o(S(N)^4)`,                                    `(AE4)`

then

`||H_N^G||=o(S(N))`.                                  `(4.1)`

Indeed `(AT3)` is `|Tr((H_N^G)^3)|=o(S^3)` and `(AE4)` is
`||wedge^2H_N^G||_HS^2=o(S^4)`, so `(OTEC)` applies directly.

This removes the qualitative rank-one branch from the projected proof
frontier.  The two remaining inputs are explicit finite-order connected
arithmetic diagrams with no hidden spectral limit.

For full slow S, analogous block diagrams must be proved uniformly across
the `O(log log N)` Hardy blocks with summable cross-block decay.  The
existing block-Schur, remote-tail and OpenAI diagram-budget modules then
provide the assembly.

## 5. Why current results do not yet prove the diagrams

`(AT3)` is signed and benefits from exact cubic model cancellation, but it
is a fixed-target six-von-Mangoldt correlation.  `(AE4)` is positive after
the joint sixteen-branch expansion and is a fixed-target eight-von-Mangoldt
correlation.  Dirichlet GRH locates individual zeros; it does not give these
cross-character connected moments.

Li--Liu's 2026 minor-arc fourth moment averages the Goldbach target and does
not preserve the Hardy Gram determinants or exclude the selected `N` from
its exceptional set.  The all-short-interval Gowers theorem applies to
finite-complexity independent linear forms; the fixed reflection
`t+(N-t)=N` remains a dependent system.  Neither source implies `(AT3)` or
`(AE4)`.

The formulas nevertheless give a narrower research target than a generic
operator-valued fourth moment.  OpenAI's signed tensor diagrams should be
applied first to `(C3D)`, while the Euclidean/exterior routing applies to the
two determinants in `(E4D)`.

## 5A. Later Volterra reduction

The subsequent notes
`folded-cubic-volterra-moment-identity.md`,
`tail-rank-two-mean-variance-connector.md` and
`complete-volterra-exterior-order-formula.md` sharpen this frontier.
After `(AE4)` is imposed, `(AT3)` is equivalent to one explicit linear
upper-half trace `M_1(N/2)=o(S(N))`. Moreover `(AE4)` itself is exactly the
sum of two one-dimensional positive Volterra increment energies. Thus the
six/eight-von-Mangoldt descriptions in this note are correct raw expansions,
but they are no longer the shortest arithmetic formulation.

The still later `volterra-block-trace-exterior-connector.md` removes the
cubic input altogether. The exact half-space block form gives projected slow
S from the ordinary upper-half trace `(TW-G)` and `(AE4)/(VE-SCALAR)`.
Accordingly `(AT3)` remains a valid sufficient statistic, but it is not part
of the shortest current proof interface.

The block proof actually needs only the exterior operator norm
`(VE-OP):s_1(H)s_2(H)=o(S^2)`; `(AE4)/(VE-SCALAR)` is a stronger
Hilbert--Schmidt sufficient condition.

## 6. Verification

`verify_odd_trace_exterior_diagrams.py` checks the cubic rank-one cycle,
the exterior integral `(W2I)`, the fourfold determinant identity `(E4D)`,
reflection-self-adjoint constructions and exact arithmetic/model branch
cancellation.
