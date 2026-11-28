# Uniform Interval Cumulants of Prime Defect Events

## 1. Setup

Let `I` be any interval of `L` consecutive integers.  Fix a target `N` and
distinct primes `p_1,...,p_k`.  For `x` uniform on `I`, define

`X_p(x)=1_(p divides x(N-x))`.                           `(1.1)`

Write `nu_p=1` when `p divides N` and `nu_p=2` otherwise, and
`a_p=nu_p/p`.  On a complete CRT period the variables `X_p` are mutually
independent with means `a_p`.  The point here is to control their connected
cumulant on an arbitrary interval without assuming that the CRT product is
smaller than `L`.

## 2. Product-free joint moment estimate

For a subset `S` of the primes, put

`m(S)=E_I prod_(p in S)X_p`.

The simultaneous divisibility condition occupies exactly

`nu_S=prod_(p in S)nu_p`

residue classes modulo `d_S=prod_(p in S)p`.  Each residue class occurs in
`I` either `floor(L/d_S)` or `ceil(L/d_S)` times.  Therefore

`|m(S)-prod_(p in S)a_p|<=nu_S/L<=2^|S|/L`.             `(2.1)`

Crucially, the right side does not contain `d_S` or the full CRT product.

## 3. Connected cumulant theorem

For `k>=2`, let

`kappa_I(p_1,...,p_k)
 =sum_(pi partition [k]) (|pi|-1)!(-1)^(|pi|-1)
    prod_(B in pi)m(B)`                                 `(3.1)`

be the joint cumulant.

**Theorem 3.1.** Uniformly in the interval, target, and distinct primes,

`|kappa_I(p_1,...,p_k)|<=(2k)^k/L`.                    `(3.2)`

**Proof.** Replace each `m(B)` in (3.1) by the independent moment
`a(B)=prod_(i in B)a_(p_i)`.  The resulting cumulant is zero.  Since all
moments lie in `[0,1]`, telescoping a product over the blocks of `pi` and
using (2.1) gives

`|prod_(B in pi)m(B)-prod_(B in pi)a(B)|
 <=L^(-1)sum_(B in pi)2^|B|<=2^k/L`.                   `(3.3)`

The last inequality holds for every partition of a `k>=2` element set.
Writing `S(k,r)` for a Stirling number of the second kind,

`sum_pi(|pi|-1)!=sum_(r=1)^k S(k,r)(r-1)!
 <=sum_(r=1)^k r^(k-1)<=k^k`,                          `(3.4)`

because `S(k,r)r!` counts surjections and is at most `r^k`.  Combining
(3.3)--(3.4) proves (3.2). `□`

More generally, if each distinct prime forbids at most `D` residue classes
of one affine free variable, the same proof gives

`|kappa_I|<=(Dk)^k/L`.                                  `(3.5)`

## 4. Direct centered-moment form

The high-trace expansion needs a centered product more directly than it
needs the cumulant. Put `Y_p=X_p-a_p`. Expanding the product and replacing
each joint moment by its independent CRT value gives exact cancellation of
the independent part:

`E_I prod_(i=1)^k Y_(p_i)
 =sum_(S subset [k])(-1)^(k-|S|)
   [m(S)-a(S)]prod_(i notin S)a_(p_i)`.                 `(4.1)`

Consequently (2.1) implies the product-modulus-free estimate

`|E_I prod_(i=1)^k(X_(p_i)-a_(p_i))|
 <=(3^k-1)/L`.                                         `(4.2)`

More generally, let the event at `p` be membership in an arbitrary set of
at most `D` residue classes of one free affine variable, and center it by
its complete-period density. For distinct primes,

`|E_I prod_(i=1)^k Y_(p_i)|
 <=((D+1)^k-1)/L`.                                     `(4.3)`

No prime-size, CRT-product, or ordering assumption occurs in (4.2)--(4.3).
Degenerate primes for which an affine coefficient vanishes modulo `p` must
first be assigned to the existing collision/rank class; after that, every
fresh prime has a bounded residue set and the estimate applies.

## 5. High-trace scale

If `L>=N^c` for a fixed `c>0` and

`k=O(log log N)`, then

`(2k)^k=exp(O(log log N log log log N))=N^o(1)`,

so

`|kappa_I|<=N^(-c+o(1))`,                              `(5.1)`

and the same conclusion holds for the centered moment (4.2).

This is precisely the label-count regime in the reflected connected-trace
criterion.  The estimate remains valid when the product of the participating
primes is much larger than the interval.

## 6. AFEC leaf certificate and exact scope

The theorem closes any connected defect cluster which, after conditioning
the other trace variables, has all distinct prime labels acting as bounded-
residue conditions on **one genuinely free interval variable**.  It supplies
the small connected edge that ordinary absolute CRT-period estimates lose
once `Q>L`.

In the notation of `all-scale-forest-extraction-criterion.md`, (4.3) is a
new form of the CRT certificate:

**Boundary-Walsh leaf certificate.** After conditioning all other labels, a
trace leaf ranges over an interval of length `L`, carries `k` distinct fresh
prime labels, and each label deletes at most `D=O(1)` residues. If

`log L-k log(D+1)`                                      `(6.1)`

exceeds the forest-code and stopping entropy assigned to that leaf, then
the leaf contributes the required negative energy, independently of the
full CRT product. In particular, for `L>=N^c` and
`k=O(log log N)`, its normalized contribution is `N^(-c+o(1))`.

Thus every rank-one, distinct-label, fixed-interval forest leaf is now
controlled on both sides of the old period threshold. This strictly
strengthens the earlier large-period estimate, which required averaging one
fresh prime slot against its original harmonic measure.

It does not by itself close slow S for three reasons.

1. Repeated prime labels and rank-deficient affine systems need separate
   collision/rank treatment; the package already contains those modules.
2. A shared cycle may leave several coupled free variables rather than one
   interval variable.  The one-dimensional residue-class count then has to
   be replaced by a lattice boundary estimate.
3. Expanding `Lambda=-mu*log` and summing over all divisor subsets can erase
   the `1/L` gain through parity-sized coefficient entropy.  The priority
   Mobius collapse removes many such branches but leaves the zero-label
   original prime channel.

The surviving `a=b=1` failure/failure kernel is different: it has no marked
prime-defect label after the priority--Mobius recombination and restores the
original `Lambda(x)Lambda(N-x)` channel. For that zero-label state `k=0`,
(4.2) is the identity `1=1` and supplies no saving. Therefore the theorem
cannot honestly be promoted to a proof of `(AFEC)` or `(PCB-RE)`.

Thus (3.2) and (4.2) are genuine new large-prime connectors for rank-one
conditioned fibers, not a proof of `(PCB-RE)`. The next positive target is a
multi-variable version whose error depends on lattice boundary complexity
rather than the determinant/product of all prime moduli, followed by a
coefficient-summable Mobius merge.

## 7. Verification

`verify_interval_prime_cumulants.py` uses exact rational arithmetic to:

1. enumerate interval joint moments for arbitrary starts, targets and prime
   subsets;
2. verify (2.1);
3. compute cumulants from all set partitions;
4. verify the direct centered-moment bound (4.2);
5. verify (3.2) and exact vanishing on complete CRT periods.
