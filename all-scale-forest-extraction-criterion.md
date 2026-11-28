# All-Scale Forest Extraction Criterion

## 1. Normalized connected patterns

Fix a finite Hardy block and an even trace order

`2m`, `m<=(log log N)^C`.                              `(1.1)`

Expand the jointly centered rough/success decomposition, the stopped paths,
and the dyadic endpoint/cofactor cutoffs, but do not take absolute values
before the `D_N+K_N` model terms have been combined. Normalize every local
solution-count edge by

`sqrt(AB) max(1,n/(AB))`.                              `(1.2)`

The forest code and probability-weighted stopped paths give total pattern
mass

`exp((log log N)^O_C(1))`.                              `(1.3)`

## 2. Extraction alternatives

Assume that every connected normalized pattern has at least one of the
following certificates after conditioning the remaining labels:

1. **Popoviciu certificate.** A full or rectangularly truncated coefficient
   matrix has smaller dyadic coefficient scale

   `A>=N^(1/(log log N)^2)`.                            `(2.1)`

2. **CRT certificate.** A connected local residue tensor has period `Q` and
   interval length `L` with `Q<=L^(1-epsilon_0)`, and its negative energy
   `epsilon_0 log L` exceeds the pattern-code and stopping costs. Several
   independent CRT certificates may be combined to meet this budget.

   The period restriction may instead be replaced by the
   **boundary-Walsh leaf certificate**: after conditioning the other labels,
   one genuinely free interval variable of length `L` carries `k` distinct
   fresh prime events, each supported on at most `D=O(1)` residues. The
   centered leaf coefficient is then at most

   `((D+1)^k-1)/L`,                                    `(2.2)`

   so the available negative energy is
   `log L-k log(D+1)+O(1)`, with no dependence on the CRT product.

3. **Rank certificate.** The determinant-free divisibility system has enough
   nonzero triangular or simultaneous rank that its saving exceeds the
   forest-code entropy plus `(1/2+epsilon_0)log log N` per normalized stopping
   bit.

4. **Model certificate.** The pattern is exactly a diagonal/local-density
   component of the jointly assembled `D_N+K_N` model and cancels before
   norms are taken.

Call this statement `(AFEC)`.

## 3. Quantitative payment

Certificate 1 contributes, by the all-scale and truncated connector theorems,

`A^(-1/96+epsilon)
 <=exp(-c log N/(log log N)^2)`.                        `(3.1)`

This dominates (1.3), all dyadic losses, and every fixed power of `log N`
coming from the normalized stopping cost.

Certificate 2 contributes either `Q/(2L)<=L^(-epsilon_0)/2` by the connected
CRT tensor or `((D+1)^k-1)/L` by the boundary-Walsh leaf theorem, and pays
the required budget by hypothesis. Certificate 3 contributes
exactly the required negative energy by the weighted rank theorem.
Certificate 4 contributes zero.

Hence every connected trace pattern has total normalized mass

`<=(log N)^(-c_1 m)`                                   `(3.2)`

after increasing the supply cutoff exponent `K` and choosing the trace
constants in their allowed order.

## 4. From extraction to the critical block

Summing (3.2) over the probability-weighted pattern space and taking the
`2m`-th root gives a fixed power-log saving for both residual targets

`||K_N^(RR)||=o(S(N))`, `||K_N^(mix)||=o(S(N))`.        `(4.1)`

The prime-power correction, subpower low-coefficient part, and local-model
difference are already `o(S(N))`. Therefore

`||H_N^G||=o(S(N))`.                                   `(4.2)`

The same argument on every one of the `O(log log N)` finite Hardy blocks
gives `(RCTS)`. The block Schur bound and the proved tail localization then
yield

`||T_N||/S(N)->0`,                                     `(4.3)`

which is the surviving slow form of Hypothesis S.

## 5. Exact unproved content

All analytic estimates used after a certificate is exposed are now proved in
the package. What is not proved is `(AFEC)` itself. The possible obstruction
is a connected low-rank forest in which

- stopping/P-free constraints couple several Goldbach edges;
- almost all active prime witnesses are tautological;
- no full truncated Popoviciu matrix remains after conditioning;
- and the pattern is not an exact local-model term.

The local P-free analysis sharpens this list. Fixed affine leaves above the
CRT period threshold have a direct harmonic saving, while a clean prime
which moves one coefficient has an exact two-count reindexing. More strongly,
the clean prime-weighted rough connector retains both internal von Mangoldt
weights and any bounded multiplier of the physical endpoint; it works at
every aspect ratio, including a one-active/one-small coefficient box.

The interval defect theorem now removes the period threshold altogether for
one additional class: every fixed-interval leaf on which all active prime
labels are distinct and act on one genuinely free affine variable. Its
joint centered coefficient is `O((D+1)^k/L)`, even when the product of those
primes is much larger than `L`. Repeated labels and affine degeneracies are
still routed to collision/rank, while multi-variable shared cycles are not
covered by this one-dimensional certificate.

The reflected dilation--Cauchy audit does not add a fifth certificate.  Its
bound `N/sqrt(ze)` is dominated term by term by the direct solution count
`N/max(z,e)`.  Hence folding removes the explicit growing-shift parameter
but does not by itself control a partial-centering leaf with a nonempty
large product.  Such a leaf still needs one of the four certificates above.

Hence a remaining obstruction must retain a numerical internal prime label
across trace edges, or a genuinely nonseparable dependence on another
unconditioned label, while also preventing the exact local model from being
cancelled in the same connected pattern. Generic repeated rough-prime labels
have the additional collision saving `O(log Q/Q)`. The unresolved core is
therefore concentrated, rank-degenerate shared labels plus joint model
allocation, not a clean P-free leaf or a numerical coefficient scale.

The shared-label cycle determinant first sharpens this once more. Odd cycles
and unbalanced even cycles have a rank certificate, while incompatible
balanced even cycles vanish. At that intermediate stage the only surviving
graph is a balanced compatible even cycle with one affine parameter, which
can encode the genuine prime forms `t,N-t,N-3t` and is not automatically a
diagonal model component.

Weighted polynomial rank removes every accidental balance or compatibility
event at power-log cost. The remaining formal branch has now been reduced
further. `resolved-heavy-light-closure.md` gives the uniform saving
`W(XY)^(-1/6)` for a resolved shared label. The priority--Mobius collapse
supplies a bounded synthesis for every successful stopped coefficient and
leaves no more than one prime label. Its zero-label denominator has the
multiplicative Beta spectrum of `priority-beta-spectrum.md`, with product-law
cost `O(1/V)` per independent fiber. Thus the former heavy/light and
stopped-synthesis gaps are removed from the successful network.

Consequently the one-parameter shared-label cycle is no longer an open
branch: nonformal cycles are paid before the parameter sum is opened, and
formal cycles are paid by occupancy or the resolved heavy/light contraction.

The remaining AFEC transfer is the pure failure/mixed rough Goldbach kernel,
especially `a=b=1`, with the continuous local model retained in the same
connected pattern. Algebraic recombination restores the original `Lambda`
channel, so this last class cannot be removed by more stopped-tree
bookkeeping alone. It also has no marked defect variable to which the new
boundary-Walsh leaf estimate could apply. It requires the fixed-modulus
connected arithmetic input
identified by `(FFM)/(PCB-RE)`. This is the shortest current frontier.

The OpenAI triangular-Hilbert mixed-trace energy and Thorp signed-tensor
diagram budget have now been tested against this exact frontier. They are
valid dimension-free routing and entropy tools after a small connector is
present, but they cannot manufacture decay from joint centering. The
positive projection `P=1/2[[1,-1],[-1,1]]` has zero row and column sums and
`Tr[(PP^*)^m]^(1/(2m))=1` for every `m`; every tensor power has the same
properties. This gives a sharp obstruction to any closure based only on
positivity, centering, tensorization and high traces. The proof and exact
rational checks are in `openai-mixed-trace-zero-label-obstruction.md` and
`verify_centered_projection_obstruction.py`.
