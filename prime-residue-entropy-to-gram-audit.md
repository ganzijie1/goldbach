# Prime-residue entropy does not yet control the compressed Gram operator

## 1. What Cowan's computation establishes

For a fixed modulus `q`, let `u` be uniform on the reduced residue classes and
let

`p_x(a)=pi(x;q,a)/pi(x)`.

Cowan computes `D_KL(p_x||u)` at `x=10^8` and `q<=40`.  The values are far
into the left tail of the iid uniform multinomial model.  His theorem 4.2 is
a rigorous upper bound for that multinomial left tail.  It is not an
arithmetic upper bound for `D_KL(p_x||u)`.  The paper explicitly says that a
theoretical explanation and the relevant prime upper bounds are lacking.

This is strong evidence for dependence and suppressed residue fluctuations.
It is not, by itself, a theorem at growing `q`, at every cutoff, or for the
binary fixed-target covariance in slow S.

## 2. Entropy versus character energy

Let `G` be a finite abelian group of order `M`, `u=1/M`, and define

`hat p(chi)=sum_(a in G) p(a) overline(chi(a))`.

Parseval gives the exact identity

`chi^2(p||u)=sum_a (p(a)-u(a))^2/u(a)
             =sum_(chi!=1)|hat p(chi)|^2`.             `(EF2)`

Thus Pearson chi-square, rather than KL alone, is the scalar quantity that
equals total nontrivial character energy.  The general inequalities point in
the unhelpful direction:

`2 TV(p,u)^2 <= D_KL(p||u) <= chi^2(p||u)`.            `(EORD)`

Small KL forces small total variation, but it need not force the normalized
quadratic Fourier energy in `(EF2)` to vanish when `M` grows.

Indeed, put `delta=M^(-1/2)` and

`p_1=1/M+delta`,
`p_j=1/M-delta/(M-1)` for `2<=j<=M`.

Then

`TV(p,u)=delta -> 0`,
`D_KL(p||u)=O((log M)/sqrt(M)) -> 0`,

but

`chi^2(p||u)=M delta^2(1+1/(M-1))=M/(M-1) -> 1`.      `(ESPIKE)`

So even a proved growing-modulus KL estimate needs a quantitative
likelihood-ratio bound, a chi-square estimate, or a stronger Fourier theorem
before it yields scalar `L2` isotropy.

## 3. A terminal histogram contains no scale correlation

There is a second, independent obstruction.  Take two binary strings of
length `2B`:

- clustered: `0^B 1^B`;
- alternating: `(01)^B`.

Both have exactly uniform terminal histograms and hence terminal KL equal to
zero.  If

`e_t=2 # {s<=t:x_s=0}-t`,

then their prefix energies are

`sum_(t=1)^(2B) e_t^2
 =sum_(t=1)^B t^2+sum_(t=0)^(B-1)t^2 asymp B^3`

and

`sum_(t=1)^(2B) e_t^2=B`,

respectively.  The ratio is asymptotic to `(2/3)B^2`.  A terminal entropy
statistic therefore does not control the multiscale cumulative/Green energy
appearing in `(P2H)`, even when the terminal entropy is exactly zero.

The same point can be stated probabilistically: uniform one-time marginals
are compatible both with iid samples and with a process that repeats one
uniformly chosen residue forever.  Their lag covariances are completely
different.

## 4. Why this falls short of the odd-character projection law

The surviving covariance is

`A_N=2 V_N P_- V_N^*`,

and the required comparison is

`||A_N-B_N||=o(S(N))`.                                 `(DFG)`

Cowan's statistic sees one scalar count vector.  It does not see:

1. the Hardy-feature inner products inside `V_N^*V_N`;
2. correlations between different endpoint scales;
3. the fixed-total pairing `n+(N-n)=N`;
4. the operator norm of the centered reflection-odd compression.

Even replacing KL by terminal chi-square would only control the sum of
scalar character energies.  It would not determine the cross-scale block
matrix or its largest eigenvalue.

## 5. A valid information-theoretic sufficient condition

There is a rigorous operator-entropy route, but it requires a much stronger
arithmetic theorem.  Suppose `A_N,B_N>=0` have the same trace `tau_N`, and set

`rho_N=A_N/tau_N`, `sigma_N=B_N/tau_N`.

Quantum Pinsker gives

`||A_N-B_N||_op <= ||A_N-B_N||_1
                  <= tau_N sqrt(2 D(rho_N||sigma_N))`. `(QPI)`

Consequently the matrix relative-entropy estimate

`D(rho_N||sigma_N)=o((S(N)/tau_N)^2)`                  `(QRE)`

would imply `(DFG)`.  A trace mismatch can be handled separately by adding
`|Tr A_N-Tr B_N|=o(S(N))` and normalizing each positive operator.

This is a genuine sufficient theorem, not a proof: `(QRE)` is an
operator-valued, all-scale assertion and is far stronger than the observed
scalar terminal KL.  Proving it would require the same missing fixed-modulus
binary-prime information in a different language.

## 6. The useful research reformulation

The empirical signal should be tested at the level it could actually help.
Split the synthesis into the `O(log log N)` surviving scale blocks,
`V_N=sum_j V_(N,j)`, and seek uniform bounds for

`2 P_- V_(N,j)^* V_(N,k) P_- - B_(N,jk)`              `(MEI)`

in operator or Hilbert--Schmidt norm, including off-diagonal `j!=k` blocks.
Equivalently, measure a matrix-valued structure factor near zero target
frequency, not only a terminal residue histogram.  This is the common
interface between information theory, hyperuniformity, frame theory and the
periodized `H^-1` bridge.

The correct conclusion is therefore:

- Cowan supplies a new empirical reason not to use an iid/Wishart model;
- low scalar KL alone cannot prove the spectral hypothesis;
- a growing-modulus, multiscale chi-square or matrix-relative-entropy theorem
  could become a real connector, but no audited source currently proves it.

## 7. Primary sources

- A. Cowan, *The relative entropy of primes in arithmetic progressions is
  really small*, arXiv:2504.20691.
- S. Torquato and F. H. Stillinger, *Local density fluctuations,
  hyperuniformity, and order metrics*, arXiv:cond-mat/0311532.
- E. A. Carlen, *A remainder term for Holder's inequality for matrices and
  quantum entropy inequalities*, arXiv:1605.04581.
- D. Hawat, G. Gautier, R. Bardenet and R. Lachieze-Rey, *On estimating the
  structure factor of a point process, with applications to hyperuniformity*,
  arXiv:2203.08749.
