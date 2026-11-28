# Campanato--Commutator Norm Equivalence

## 1. The missing reverse inequality

Earlier modules proved

`||T_G||<=C_AC Gamma(G)<=2C_AC delta(G)`.             `(CE1)`

Here `delta` uses only same-shell and adjacent-shell RMS differences.  The
reverse estimate also holds for the fixed weights

`r(u)=e^(-2)u^(-3)`, `s(u)=e^(-2)(1-u)^(-3)`.

Let `P_k,Q_k` be the normalized `r,s` laws on `I_k`.  Since both densities
vary by at most fixed factors on one dyadic shell,

`P_k<=64Q_k`, `Q_k<=64P_k`,                       `(CE2)`

and pointwise on `I_k`,

`r/s >=R_k/(64S_k)`.                                  `(CE3)`

## 2. Adjacent shells are rank two

For input shell `I_(k+1)` and output shell `I_k`, Volterra support is the
full rectangle.  The block kernel is

`G(u)-G(v)=G(u) tensor 1-1 tensor G(v)`,

so the block has rank at most two.  Therefore

`sqrt(R_kS_(k+1))Omega_(k,k+1)
 =||T_(k,k+1)||_HS`

`<=sqrt(2)||T_(k,k+1)||<=sqrt(2)||T_G||`.             `(CE4)`

The shell masses satisfy

`sqrt(R_kS_(k+1))>=sqrt(3)e^(-2)2^(k/2)/2`.          `(CE5)`

Thus

`2^(k/2)Omega_(k,k+1)<=C_1||T_G||`.                  `(CE6)`

## 3. Same-shell triangular blocks recover variance

Let `A_k` be the diagonal triangular block from `L2(s)` to `L2(r)`, and let
`A_k^s` be the same formula from `L2(s)` to itself.  Equation `(CE3)` gives

`||A_k^s||<=8sqrt(S_k/R_k)||A_k||`.                   `(CE7)`

Its skew part has the full rank-two kernel `G(u)-G(v)`.  The exact singular
value formula gives

`S_k sqrt(Var_(Q_k)G)=||A_k^s-(A_k^s)^*||`

`<=2||A_k^s||`.                                       `(CE8)`

Hence

`sqrt(R_kS_k)sqrt(Var_(Q_k)G)<=16||T_G||`.            `(CE9)`

By `(CE2)`,

`Omega_(k,k)^2<=130 Var_(Q_k)G`.                     `(CE10)`

Also

`sqrt(R_kS_k)>=sqrt(3/2)e^(-2)2^(k/2)`.              `(CE11)`

Combining `(CE9)--(CE11)` proves

`2^(k/2)Omega_(k,k)<=C_0||T_G||`.                    `(CE12)`

## 4. Exact equivalence of all three analytic formulations

Taking the supremum in `(CE6)` and `(CE12)` gives

`delta(G)<=C_rev||T_G||`.                             `(CE13)`

Together with `(CE1)` and `(AC4)--(AC6)`,

`||T_G|| asymp delta(G) asymp Gamma(G)`,              `(CE14)`

with absolute constants independent of the endpoint cutoff and the number
of shells.

The scaled moving weights are relatively `1+o(1)` equivalent on the active
range, while the omitted endpoint block is `o(S(N))`.  Therefore

`(VC-G) <=> (AC-G) <=> (FM-G) <=> (FSM-G)`.           `(CE15)`

Combining `(CE15)` with the two-anchor theorem gives the final scalar
equivalence

`projected slow S <=> (FSM-G)`.                       `(CE16)`

Thus the unresolved theorem is exactly: for every fixed annulus index `k`
and fixed local sine mode `m`, its two-von-Mangoldt Goldbach discrepancy
tends to zero.  Local Selberg variation decay recovers uniformity over all
active endpoint annuli. No extra terminal scalar, growing frequency window,
four-prime variance or operator-valued condition remains.

## 5. Verification

`verify_campanato_commutator_equivalence.py` checks:

- shell mass bounds and normalized density comparison;
- rank at most two and HS/operator comparison on adjacent blocks;
- same-shell skew singular values and variance recovery;
- both directions of `(CE14)` on random and stress step symbols.
