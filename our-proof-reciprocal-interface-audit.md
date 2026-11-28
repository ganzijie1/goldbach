# Our Proof Reciprocal/Kloosterman Interface Audit

## 1. Scope

The public dashboard at
https://our-proof.com/goldbach is useful as a current index of formally
checked finite propositions.  This note audits the two visible results that
are closest to the fixed-conductor `2/2` Ratios remainder.  It does not use
the dashboard's editorial percentage as a theorem or as a probability of
success.

The relevant receipts, inspected on 28 November 2026, are:

- `OP-Q-33cab7c7241ff16c021a`, "complete reciprocal class ambiguity
  Fourier, non-unit spikes and source-difference-list energy bound";
- `OP-Q-e3fce79936e4330e5f37`, "composite periodic two-shift trace-class
  Cauchy and interval completion bound".

Both uploaded Lean files are accepted by Lean/mathlib with only
`propext`, `Classical.choice`, and `Quot.sound`.  This certifies the exact
implications stated in those files.  It does not automatically certify a
stronger analytic interpretation of their titles.

## 2. The exact external input in `OP64_000547`

Write `kl_p(l,t)` for the normalized complete Kloosterman sum in the Lean
file and

`G_(s,t)(l)=kl_p(a(l-k),as) conjugate(kl_p(al,at)).`         `(OPA1)`

The main theorem assumes, rather than proves, the complete four-point bound

`|sum_l G_(s,t)(l) conjugate(G_(v,v')(l))| <= F sqrt(p)`    `(OPA2)`

for nonzero parameters and `(s,t)!=(v,v')`.  It also assumes the ordinary
normalized Weil bound.  Under these inputs the file proves the Fourier and
Parseval identities, CRT factorization, the treatment of zero-parameter
spikes, and the energy estimate

`En(k) <= U`,                                                `(OPA3)`

where

`U=4 C^4 [K^8 N + F^2 N^2/sqrt(R)`

`         + K^4 F N b/sqrt(r) + 4 K^6 N b`

`         + 3 K^4 b^2/q].`                                 `(OPA4)`

It then proves, for each source difference `delta`,

`S(delta) <= A^2 sqrt(R M U)`                               `(OPA5)`

and sums this pointwise bound as

`sum_(delta in D) S(delta) <= |D| A^2 sqrt(R M U).`          `(OPA6)`

Thus the formalization is a genuine and useful conditional transfer lemma.
The four-point square-root cancellation `(OPA2)` remains a separate
arithmetic-geometric input.  A Deligne--Katz/Fouvry--Kowalski--Michel
correlation theorem is the natural candidate, but its exceptional tuples
must be matched to the exact nonzero and unequal-pair hypotheses before it
can be substituted.

## 3. The exact external input in `OP64_000427`

The second file factors a composite trace through two prime moduli and
proves completion of a finite interval.  Its main theorem explicitly
assumes the two local complete-correlation estimates

`|sum_x K_a(x+h) conjugate(K_a(x)) e_p(xi x)|`

`    <= corrCapA sqrt(p_a),`                                `(OPA7)`

and the analogous estimate modulo `p_b`.  The proved interval bound is
therefore a transfer of local square-root cancellation, not a proof of that
cancellation.

This module can be reused after the local trace functions and all
exceptional shifts have been identified.  It cannot by itself provide a
new coefficient-sensitive saving.

## 4. Comparison with the missing second-`H` theorem

The current Ratios target is

`K_centered << P q^(-omega+epsilon),`                       `(MSH-R)`

where the arbitrary-coefficient large-sieve baseline is `K<<X`, so the
missing improvement is `H q^omega`.

The Our Proof energy conclusion is insensitive to coefficient signs:
its hypotheses retain only `|c_t|<=C`, `|a_i|<=A`, cardinalities `N,M,|D|`,
and the complete-correlation constants `K,F`.  Replacing every Mobius sign
by an arbitrary unit complex phase leaves `(OPA4)--(OPA6)` unchanged.
Moreover `(OPA6)` takes absolute values before summing over source
differences.

That sign blindness is decisive.  The ordinary arbitrary-coefficient
Kloosterman/character large sieve already gives only the flat Ratios scale
`K<<X`; `(MSH-R)` requires the simultaneous Mobius weights and the signed
direct/swapped main-term subtraction.  Consequently the two Lean modules
do not, on their own, supply the missing second `H` or a fixed `q^omega`
saving.

They remain useful in a narrower role:

1. discharge the local Fourier, CRT, spike and completion algebra;
2. isolate the exact four-point sheaf correlation theorem to be cited;
3. control a noncollision block after the Mobius cancellation has already
   been preserved by an upstream relative-trace or dispersion identity.

## 5. Favorable-scale ledger

Take `R=Q`, `q,r=Q^(1/2)`, `K,F,C,A,b=Q^o(1)`, and
`N=M=Q^nu` with `0<=nu<=1/2`.  Then `(OPA4)` has exponent `nu` and

`A^2 sqrt(R M U)=Q^(1/2+nu+o(1)).`                         `(OPA8)`

This is exactly `sqrt(R)` times the source-cardinality scale.  It is a good
local energy estimate, but it contains no saving produced by Mobius signs.
The script `verify_our_proof_reciprocal_interface_audit.py` checks this
piecewise exponent calculation and the pointwise-to-total ledger.

## 6. Safe conclusion

The community site contributes a formally verified local analytic
interface, not the fixed-conductor Ratios asymptotic.  The remaining route
is still one of the following:

- prove `(OPA2)` with all exceptional tuples classified and insert it
  before coefficient signs are discarded, then find a second signed
  averaging step;
- retain the Mobius weights in a coefficient-sensitive relative trace;
- prove the linked wraparound dispersion target `(MSH-L)` directly.

No Goldbach theorem or `2/2` Ratios power saving is claimed in this audit.

