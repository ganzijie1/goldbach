# Nearest-Shell Collapse of the Campanato Target

## 1. Mean--variance identity on shell pairs

Use the fixed shell measures from `(DC1)`. Let `P_k` be the probability
measure `r 1_(I_k)/R_k` and `Q_k` the probability measure
`s 1_(I_k)/S_k`. Define

`a_k=E_(P_k)G`, `b_k=E_(Q_k)G`,

`v_k=Var_(P_k)G`, `w_k=Var_(Q_k)G`.

Independence in `(DC3)` gives the exact identity

`Omega_(k,ell)^2=v_k+w_ell+|a_k-b_ell|^2`.            `(NS1)`

No smoothness or continuity of `G` is used.

## 2. Only diagonal and adjacent pairs are needed

Put

`delta(G)=sup_k 2^(k/2)
 max{Omega_(k,k),Omega_(k,k+1)}`.                     `(NS2)`

Clearly `delta(G)<=epsilon(G)`. Conversely, `(NS1)` gives

`sqrt(v_k),sqrt(w_k),|a_k-b_k|
 <=delta(G)2^(-k/2)`,                                 `(NS3)`

and

`|a_k-b_(k+1)|<=delta(G)2^(-k/2)`.                    `(NS4)`

For `ell>k`, telescope

`a_k-b_ell=sum_(j=k)^(ell-1)(a_j-b_(j+1))`

`            +sum_(j=k+1)^(ell-1)(b_j-a_j)`.         `(NS5)`

With `q=2^(-1/2)`, equations `(NS3)--(NS5)` imply

`|a_k-b_ell|
 <=[(1+q)/(1-q)]delta(G)2^(-k/2)`.                   `(NS6)`

Substitution in `(NS1)` proves

`epsilon(G)<=C_NS delta(G)`,                          `(NS7)`

where one may take

`C_NS=sqrt(2+[(1+q)/(1-q)]^2)<6.1`.                  `(NS8)`

Together with `(DC7)`,

`||T_G||<=C_DC C_NS delta(G)`.                        `(NS9)`

## 3. Reduced arithmetic theorem

For the normalized central Goldbach path, it is enough to prove

`sup_k 2^k Omega_(k,k)(G_N)^2=o(1)`,

`sup_k 2^k Omega_(k,k+1)(G_N)^2=o(1)`.                `(NS-G)`

There are only `O(sqrt(log N))` active shells after the moving cutoff, and
`(NS-G)` is uniform, so no count of shells appears in `(NS9)`. Every term is
a local same-scale or factor-two adjacent-scale interval-discrepancy square.
The former all-pairs target `(DC-G)` is equivalent to this nearest-neighbor
target up to the absolute constant `(NS8)`.

This is a stricter localization than generic fourth-moment control. It asks
for fixed-even-target four-von-Mangoldt cancellation only on adjacent
endpoint scales, with exact arithmetic/model centering. Existing
target-averaged fourth moments still do not provide it.

## 4. Tensor routing interpretation

The shell interaction graph for the arithmetic input is now a path: loops
encode `Omega_(k,k)` and nearest-neighbor edges encode
`Omega_(k,k+1)`. OpenAI Euclidean placement charges only bounded local
distance for these primitive blocks. The deterministic telescope generates
all long edges with the summable factor in `(NS6)`, so no direct arithmetic
estimate is needed for distant shell pairs.

This is the point at which Euclidean geometry genuinely reduces proof
complexity: it certifies that local scale edges suffice for global routing.
It does not prove the local edge amplitudes in `(NS-G)`.

## 5. Verification

`verify_nearest_shell_campanato.py` checks:

- the exact probability mean--variance identity `(NS1)`;
- the telescoping identity `(NS5)`;
- the constants `(NS6)--(NS8)` for random weighted step paths;
- equivalence of the all-pairs and nearest-pair seminorms;
- constant, alternating, ramp, single-jump and random multiscale paths.
