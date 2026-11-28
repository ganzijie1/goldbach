import math
import numpy as np


def cyclic_frame(n: int, seed: int) -> int:
    rng = np.random.default_rng(seed)
    density = 0.3 + rng.random(n)
    density /= density.mean()
    fourier = np.fft.ifft(density)
    gram = np.empty((n, n), dtype=complex)
    for i in range(n):
        for j in range(n):
            gram[i, j] = fourier[(i - j) % n]
    eigenvalues = np.linalg.eigvalsh((gram + gram.conj().T) / 2)
    assert np.max(np.abs(np.sort(eigenvalues) - np.sort(density))) < 1e-10
    assert eigenvalues[0] >= density.min() - 1e-10
    assert eigenvalues[-1] <= density.max() + 1e-10

    keep = np.sort(rng.choice(n, size=max(2, n // 2), replace=False))
    compressed = gram[np.ix_(keep, keep)]
    compressed_values = np.linalg.eigvalsh((compressed + compressed.conj().T) / 2)
    assert compressed_values[0] >= density.min() - 1e-10
    assert compressed_values[-1] <= density.max() + 1e-10
    return 5


def primes(limit: int) -> list[int]:
    out = []
    for value in range(2, limit + 1):
        if all(value % p for p in out if p * p <= value):
            out.append(value)
    return out


def main() -> None:
    checks = 0
    for n in range(5, 38):
        for seed in range(1, 9):
            checks += cyclic_frame(n, 100 * n + seed)

    rng = np.random.default_rng(20261127)
    for _ in range(128):
        a = rng.uniform(0.2, 2.0, size=5)
        b = rng.uniform(0.2, 2.0, size=7)
        tensor = np.outer(a, b).ravel()
        assert abs(tensor.min() - a.min() * b.min()) < 1e-12
        assert abs(tensor.max() - a.max() * b.max()) < 1e-12
        checks += 2

    prime_list = primes(20000)
    for cutoff in [10, 30, 100, 300, 1000, 3000, 10000, 20000]:
        selected = [p for p in prime_list if 11 <= p <= cutoff]
        log_product = sum(math.log1p(1 / p) for p in selected)
        log_integer = sum(math.log(p) for p in selected)
        assert log_product <= 0.1 * log_integer if selected else log_product == 0
        checks += 1

    print(f"torus Riesz frame from Fourier positivity: {checks} checks passed")


if __name__ == "__main__":
    main()
