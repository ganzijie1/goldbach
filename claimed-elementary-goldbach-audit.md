# Audit of the Claimed Elementary Goldbach Proof 2611.09007

## 1. Claimed result

K. Qazaqzeh and A. Rawashdeh, *An Elementary Proof of the Binary Goldbach
Conjecture* (arXiv:2611.09007), claims that the ordered representation count

`G(2n)=#{(p,q):p+q=2n}`

is `O(n/log^2 n)` and treats this as a proof that `G(2n)>0`.

Primary source:

https://arxiv.org/abs/2611.09007

The manuscript cannot be used as an arithmetic input for slow S.

## 2. An upper bound does not prove existence

With the standard meaning of big O,

`G(2n)=O(n/log^2 n)`

is compatible with `G(2n)=0` for infinitely many or all sufficiently large
`n`. It gives no lower bound.

The paper instead defines `f=O(g)` to mean that `f/g` tends to a nonzero
constant. That is an asymptotic equivalence, not big O. Under this private
definition positivity would follow only after the existence and nonzero
value of the limit had been proved. The proof does not establish such a
limit.

## 3. Invalid subtraction of asymptotics

The exact identities used in Lemma 2.4 are

`G(2x)+H(2x)=pi(2x-3)`

and the corresponding identity at `2x+2`. The manuscript replaces
`pi(2x-1)` by `pi(2x-3)` because the two quantities are asymptotic, and then
asserts an approximation between

`G(2x+2)-G(2x)` and `H(2x)-H(2x+2)`.

This subtraction is not valid. Relative asymptotics cannot be subtracted
when their main terms cancel. Here

`pi(2x-1)-pi(2x-3)`

is exactly `0` or `1`, and this local fluctuation is the same kind of
information the proposed recurrence is trying to determine. The prime
number theorem gives no error small enough to justify the displayed
`approximately` relations; the symbol is not assigned a quantitative
meaning anywhere in the lemma.

## 4. Circular induction

The proof then performs induction on the assertion that a whole function is
of an asymptotic order. A bound or limit as `n->infinity` is not a pointwise
statement inherited from the two preceding antidiagonals.

More decisively, the final case analysis excludes a contribution
`R_3=O(n/log n)` because it would force `G(2n)=O(n/log n)`, said to
contradict the induction hypothesis. This is circular: no valid recurrence
has established that the new antidiagonal inherits the desired order, and
an upper bound at previous arguments cannot exclude a larger value at the
next argument. The discarded case contains exactly the uncontrolled
prime-pair correlation.

## 5. Verdict

The claimed theorem is unproved for three independent reasons:

1. its stated standard-order conclusion would not imply positivity;
2. its key recurrence is obtained by subtracting uncontrolled relative
   asymptotics after leading cancellation;
3. its induction assumes the asymptotic behavior needed to eliminate the
   remaining case.

It supplies no bound for `(FFM)`, `(RCTS)`, the zero-label rough channel, or
even an every-target scalar Goldbach lower bound. It is excluded from the
proof chain.
