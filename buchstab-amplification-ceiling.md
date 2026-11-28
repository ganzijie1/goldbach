# Ceiling for the Maier--Buchstab Amplification

## 1. Question

The audited counterexample to full R uses fixed `u` and obtains, for selected
even `N asymp X`,

`sqrt(N)||T_N|| >> Delta(u) z^(u/2-1)`,                 `(1.1)`

where

`Delta(u)=|omega(u)-omega(u+1)|`, `z=(log X)^d`,

and `0<d<1` is fixed. For each fixed `D`, choosing a sufficiently large fixed
`u` makes (1.1) exceed `(log N)^D`; this disproves R and fast S.

Could one instead let `u=u(N)` grow and make the right side comparable with
`sqrt(N)`, thereby disproving the surviving slow statement
`||T_N||=o(S(N))`?

## 2. Buchstab decay

The standard de Bruijn--Tenenbaum estimate is

`omega(u)=e^(-gamma)+O(u^(-u/2))`, `u>=2`.              `(2.1)`

Consequently, after changing the absolute constant,

`Delta(u)<=C u^(-u/2)`.                                `(2.2)`

This superexponential decay is essential when `u` is no longer fixed.

Primary references for (2.1) include Montgomery--Vaughan, Section 7.2, and
Tenenbaum, Chapter III.6. A convenient published survey states exactly the
bound `O(u^(-u/2))`.

## 3. Optimization

Combining (1.1)'s signal with (2.2), any extension of the same construction
based on the Buchstab density difference has amplification at most

`A(z,u)=C z^(-1)(z/u)^(u/2)`.                           `(3.1)`

For real `u>0`,

`log[(z/u)^(u/2)]=(u/2)log(z/u)`.

Its derivative is `(log(z/u)-1)/2`, so the global maximum occurs at
`u=z/e` and equals

`exp(z/(2e))`.                                         `(3.2)`

Thus, uniformly in every admissible choice of `u`,

`Delta(u)z^(u/2-1)<=C z^(-1)exp(z/(2e))`.              `(3.3)`

For `z=(log X)^d`, `0<d<1`,

`z^(-1)exp(z/(2e))=X^(o(1))`.                          `(3.4)`

Since the operator lower bound divides this amplification by `sqrt(N)` and
`N asymp X`, the strongest lower scale obtainable from this signal is only

`N^(-1/2+o(1))`.                                       `(3.5)`

The even singular series is bounded below by a positive absolute constant,
so (3.5) is `o(S(N))`.

## 4. Scope of the conclusion

This does not prove slow S and does not upper-bound the actual operator. It
proves a narrower but useful statement:

> Allowing the Buchstab parameter in the known Maier construction to grow
> cannot upgrade that construction into a counterexample to slow S.

Uniform rough-number asymptotics become harder, not easier, when `u` grows;
their errors can only weaken the construction further. A refutation of slow S
would therefore require a different arithmetic signal whose amplitude does
not have the Buchstab superexponential decay.
