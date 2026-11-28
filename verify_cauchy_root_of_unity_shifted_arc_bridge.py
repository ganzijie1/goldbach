from __future__ import annotations

import math
import random

import numpy as np


rng = random.Random(20261127)
checks = 0


def rand_complex(n):
    return np.array(
        [complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for _ in range(n)]
    )


def audit_sequence(c: np.ndarray, N: int, R: int):
    global checks
    M = N * R
    assert len(c) == M
    # A_l uses the positive exponential, hence numpy's inverse FFT times M.
    A = np.fft.ifft(c) * M
    r = c[::N]
    rhat = np.fft.fft(r) / math.sqrt(R)
    rhs = np.empty(R, dtype=complex)
    for k in range(R):
        rhs[k] = sum(A[(a * R - k) % M] for a in range(N)) / (N * math.sqrt(R))
    assert np.allclose(rhat, rhs, rtol=2e-11, atol=2e-11)
    checks += 1

    # Remove the target zero mode before applying the homogeneous energy.
    centered = r - r.mean()
    chat = np.fft.fft(centered) / math.sqrt(R)
    energy_fourier = sum(
        R * R * abs(chat[k]) ** 2 / (2.0 * k * (R - k)) for k in range(1, R)
    )
    energy_arcs = 0.0
    for k in range(1, R):
        coherent = sum(A[(a * R - k) % M] for a in range(N))
        energy_arcs += R * abs(coherent) ** 2 / (2.0 * N * N * k * (R - k))
    assert abs(energy_fourier - energy_arcs) <= 3e-9 * max(1.0, energy_fourier)
    checks += 1

    zero_mode = np.fft.fft(r)[0] / math.sqrt(R)
    assert abs(zero_mode - math.sqrt(R) * r.mean()) <= 2e-11
    assert abs(chat[0]) <= 2e-11
    checks += 2

    for k in range(R):
        coherent = sum(A[(a * R - k) % M] for a in range(N))
        lhs = abs(coherent) ** 2 / (N * N * R)
        bound = sum(abs(A[(a * R - k) % M]) ** 2 for a in range(N)) / (N * R)
        assert lhs <= bound + 2e-10
        checks += 1


for N in range(2, 12):
    for R in range(2, 15):
        M = N * R
        for _ in range(4):
            audit_sequence(rand_complex(M), N, R)

        # Cyclic convolution specialization.
        f = rand_complex(M)
        g = rand_complex(M)
        c = np.fft.ifft(np.fft.fft(f) * np.fft.fft(g))
        audit_sequence(c, N, R)


def primitive_root(p: int) -> int:
    factors = []
    x = p - 1
    q = 2
    while q * q <= x:
        if x % q == 0:
            factors.append(q)
            while x % q == 0:
                x //= q
        q += 1
    if x > 1:
        factors.append(x)
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in factors):
            return g
    raise AssertionError("no primitive root")


# Parity-twisted character identity RU-CHI for prime moduli.  The endpoint
# sequence is supported on units, as required by the exact identity.
for p in (3, 5, 7, 11, 13, 17):
    g = primitive_root(p)
    log_g = {}
    x = 1
    for t in range(p - 1):
        log_g[x] = t
        x = (x * g) % p
    for length_factor in (1, 2, 4):
        length = length_factor * p
        f = rand_complex(length)
        for n in range(length):
            if n % p == 0:
                f[n] = 0
        for beta_num in range(0, 2 * p + 1):
            beta = beta_num / (p * length * 2.0)
            S = []
            for a in range(p):
                S.append(
                    sum(
                        f[n] * np.exp(2j * math.pi * n * (a / p - beta))
                        for n in range(length)
                    )
                )
            lhs = sum(z * z for z in S)
            rhs_chars = 0j
            for j in range(p - 1):
                def chi(n: int):
                    if n % p == 0:
                        return 0j
                    return np.exp(2j * math.pi * j * log_g[n % p] / (p - 1))

                P = sum(
                    f[n] * chi(n) * np.exp(-2j * math.pi * n * beta)
                    for n in range(length)
                )
                Pbar = sum(
                    f[n] * np.conjugate(chi(n)) * np.exp(-2j * math.pi * n * beta)
                    for n in range(length)
                )
                rhs_chars += chi(-1) * P * Pbar
            rhs = p * rhs_chars / (p - 1)
            assert abs(lhs - rhs) <= 2e-8 * max(1.0, abs(lhs))
            checks += 1

print(f"Cauchy root-of-unity shifted-arc bridge verification passed: {checks} checks")
