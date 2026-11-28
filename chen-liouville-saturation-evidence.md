# Chen--Liouville Saturation Evidence Record

Inspection date: 2026-11-28 (Asia/Shanghai).

## 1. Upstream snapshots

| Input | Inspected revision | Scope used here |
|---|---|---|
| `Our-Proof/The-global-1-plus-2-Goldbach-conjecture` | `dde0e2c8ac9f796ca9abae1917b809dac2160e38` | Repository claim that every even `N >= 4` is prime plus a prime or a product of two distinct primes, under Dirichlet GRH |
| `Visio-Vanitas/buchstab-switching`, `feat/k2-pure-grh-v436` | `793ea3b730fd303ea5a3a83fae3e09c5afeb7515` | Pure-GRH `1+2` rays; the repository explicitly leaves the finite interval below its ray threshold open |
| Same repository, `feat/one-plus-one-v436` | `a477ae933c0384b8a8318d1736e60fd07f865898` | Exceptional-set, short-interval, and Linnik--Goldbach top-level deductions |
| `1+1/OnePlusOne/External/Premises.lean` on that branch | file revision `d5081e7a2dae5d8067c43d92cf35403ce12f0ee4` | Confirms that the three substantive analytic inputs are fields of `OnePlusOnePremises`, not theorems derived from RH/GRH inside Lean |

Primary URLs:

- https://github.com/Our-Proof/The-global-1-plus-2-Goldbach-conjecture
- https://github.com/Visio-Vanitas/buchstab-switching/tree/feat/k2-pure-grh-v436
- https://github.com/Visio-Vanitas/buchstab-switching/tree/feat/one-plus-one-v436/1%2B1
- https://github.com/Visio-Vanitas/buchstab-switching/blob/feat/one-plus-one-v436/1%2B1/OnePlusOne/Main.lean
- https://github.com/Visio-Vanitas/buchstab-switching/blob/feat/one-plus-one-v436/1%2B1/OnePlusOne/External/Premises.lean

## 2. Exact verification

Command:

`python verify_chen_liouville_saturation_bridge.py --exact-limit 10000`

Result:

`Chen--Liouville exact checks: 14,997 passed`

For every even `4 <= N <= 10000`, the verifier checked with integer
arithmetic:

1. `C_H(N)-L_H(N)=2G(N)`;
2. `G(N)=0` iff `L_H(N)=C_H(N)`;
3. `G(N)>0` iff `L_H(N)<C_H(N)`.

The script also passed Python bytecode compilation.

## 3. Finite FFT diagnostic

Command:

`python verify_chen_liouville_saturation_bridge.py --exact-limit 10000 --fft-limit 1000000`

Results:

- maximum FFT rounding residual: `2.183e-11`;
- binary Goldbach exceptions in `[4, 10^6]`: `0`;
- minimum `1-rho_H(N)` in `[524288,1000001)`: `0.52666177`, attained
  at `N=954658`, with `C_H(N)=28599` and `G(N)=7531`;
- the corresponding `(1-rho_H(N)) log log N` is `1.38113235`.

Across the reported dyadic bins, the scaled minimum is of order one. This
suggests testing a quantitative anti-saturation scale

`1-rho_H(N) >= c/log log N`,

but the finite diagnostic is not evidence that such a bound holds for all
targets. Proving even the strict inequality `rho_H(N)<1` for every target is
equivalent to binary Goldbach in this framework.

