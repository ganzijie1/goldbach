# Counterexample to the Twisted BFW `2sqrt(q)` Candidate

## 1. Scope of the falsification

Let `B_1` be the untwisted incidence operator from
`twisted-bfw-incidence-correspondence.md`, acting on `ell^2(k^x)`:

`B_1(t,s)=#\{r in k^x\{-1}: t=G_r.s in k^x\}`,

`G_r.s=r^3(s+r+1)/(rs-r-1)`.

The candidate local estimate was

`||P B_1 P||<=2sqrt(q)`,                               `(TBIC-R)`

where `P` removes constants on `k^x`.  The target specialization really
has `delta=1`, so a counterexample here cannot be dismissed as an
irrelevant character twist.

`(TBIC-R)` is false at `q=113`.

This does **not** refute projected Li--Liu Hypothesis `R_G` or slow
Hypothesis `S`.  `(TBIC-R)` was a sufficient local strengthening introduced
by the BFW--Jacquet route, not an equivalent formulation of either global
hypothesis.

## 2. Exact integer certificate

Index coordinates by `s=1,...,112`.  Let `z` be the integer vector

`(-1,-1,0,0,0,-1,0,2,0,2,0,1,1,0,-2,0,1,-1,0,0,0,1,-1,-1,-1,0,-1,-1,1,0,-2,0,1,0,-1,1,1,-1,1,0,1,0,0,2,0,2,-2,0,0,1,-1,-1,-1,0,1,-1,-1,1,0,-1,-1,-1,1,0,0,-2,2,0,2,0,0,1,0,1,-1,1,1,-1,0,1,0,-2,0,1,-1,-1,0,-1,-1,-1,1,0,0,0,-1,1,0,-2,0,1,1,0,2,0,2,0,-1,0,0,0,-1,-1)`.

Its coordinate sum is `-2`.  Define

`v=56z+1`.

Since there are `112` coordinates, `sum_s v_s=0`, so `Pv=v`.  Put
`y=B_1v`.  Direct integer evaluation of the incidence relation gives

`sum_s v_s^2 = 344848`,

`sum_t y_t = -110`,

`sum_t y_t^2 = 156443604`.                             `(TBRC1)`

Therefore

`||P B_1 P v||^2/||v||^2`

` =[112 sum_t y_t^2-(sum_t y_t)^2]/[112 sum_s v_s^2]`

` =4380417887/9655744`

` =453.659281... >452=4*113`.                          `(TBRC2)`

Taking square roots proves

`||P B_1 P||>2sqrt(113)`.                              `(TBRC3)`

Because `B_1` is a boundary compression of the projective Steinberg
coefficient, `(TBRC3)` also disproves the stronger candidate

`||sum_r St(G_r)||<=2sqrt(q)`                           `(TPSR-R)`

at `q=113`.

## 3. Consequences for the proof program

The exact BFW/Mellin/incidence reductions remain valid.  What fails is the
sharp constant proposed after those reductions.  Three logically distinct
replacement targets remain possible:

1. prove a uniform square-root estimate `||P B_1P||<=C sqrt(q)` with
   `C>2` and check the global budget with that constant;
2. retain the full shell sum and prove cancellation between the regular
   incidence block and the boundary/Satake channels rather than bounding
   the regular block alone;
3. bypass this local domination and estimate the projected global
   Li--Liu quadratic form directly.

The OpenAI/Strassen and Ihara--Bass modules still correctly describe the
operator, but they now diagnose a false endpoint rather than furnish a
route to prove it.

## 4. Verification

`verify_twisted_bfw_ramanujan_counterexample.py` reconstructs `B_1` over
`F_113`, checks the certificate vector and evaluates every quantity in
`(TBRC1)--(TBRC3)` with integer arithmetic.  No floating-point singular
value is used in the proof.
