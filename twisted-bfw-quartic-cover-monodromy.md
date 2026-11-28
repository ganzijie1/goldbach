# Twisted BFW Quartic Cover and Monodromy

## 1. The correct finite cover

For `s,t in F_q^x`, the incidence equation

`t=r^3(s+r+1)/(rs-r-1)`

is equivalent to

`F_(s,t)(r)=r^4+(s+1)r^3-t(s-1)r+t=0`.               `(TBQC1)`

Because `t!=0`, `r=0` is never a root.  A simultaneous zero of the
cross-multiplied denominator and numerator would force `s=0`, so it does
not occur on the multiplicative input line.  The only excluded label that
can appear as a quartic root is

`r=-1`, and `F_(s,t)(-1)=s(t-1)`.                     `(TBQC2)`

Let `N(t,s)` count distinct `F_q`-roots of `(TBQC1)`.  The regular
incidence matrix therefore satisfies the exact identity

`B_1(t,s)=N(t,s)-1_(t=1)`.                            `(TBQC3)`

The correction is the rank-one matrix `e_1 1^T`.  Hence the right
mean-zero projection kills it and

`P B_1 P=P N P`.                                     `(TBQC4)`

Thus the counterexample to the `2sqrt(q)` endpoint is already present in
the centered quartic root-count kernel; it is not caused by the excluded
label `r=-1`.

## 2. Branch divisor

The discriminant of `(TBQC1)` with respect to `r` is

`Disc_r(F)=-t^2 D(s,t)`,                              `(TBQC5)`

where

`D=-4s^6t+27s^4t^2+18s^4t+27s^4-108s^3t^2+108s^3`

`  +162s^2t^2-216s^2t+162s^2-108st^2+108s`

`  +27t^2-54t+27`.                                   `(TBQC6)`

The displayed `D` is irreducible over `Q`.  Away from `tD=0`, the cover
is finite etale of degree four.

## 3. Generic `S_4` arithmetic monodromy

Specializing `(s,t)=(2,2)` gives

`f(r)=r^4+3r^3-2r+2`.                                `(TBQC7)`

Modulo `3`, this is the irreducible quartic `r^4+r-1`, so its Galois
group contains a four-cycle.  Modulo `13`, it factors as

`(r-4)(r^3-6r^2+2r+6)`,                              `(TBQC8)`

with irreducible cubic factor, so the group contains a three-cycle.  The
polynomial is transitive, and the only transitive subgroup of `S_4`
containing both cycle types is `S_4`.  Good specialization embeds this
group into the generic arithmetic group, which is itself a subgroup of
`S_4`; hence the generic arithmetic monodromy of `(TBQC1)` is `S_4`.

This is the correct monodromy statement for the corrected incidence.  It
must not be confused with the previously withdrawn cubic-cover model.

## 4. Trace-sheaf interpretation

On the etale locus, `N(t,s)` is the trace of the four-dimensional
permutation representation evaluated at Frobenius.  Subtracting the
constant root-count mean leaves the standard three-dimensional
representation of `S_4`:

`N(t,s)-1=Tr(St_3(Frob_(t,s)))`.                       `(TBQC9)`

Consequently `P N P` is a two-variable trace-kernel operator attached to
a rank-three middle-extension object.  Deligne's pointwise bounds control
individual correlations, but the operator norm requires a genuinely
two-variable transform theorem or a geometric decomposition of the
convolution kernel.  The `q=113` certificate shows that such a theorem
cannot have the exact constant `2` for all primes.

The viable geometric target is a constant-loss bound

`||P N P||<=C sqrt(q)`,                               `(TBQC-R)`

or a bound after adjoining the remaining local shell kernels.  Neither is
proved here.

## 5. Verification

`verify_twisted_bfw_quartic_cover_monodromy.py` checks the incidence
polynomial, its discriminant, the two specialization factorization types,
the `S_4` Galois group of `(TBQC7)`, and `(TBQC3)--(TBQC4)` entry by entry
over sampled prime fields.
