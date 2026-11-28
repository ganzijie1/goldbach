from fractions import Fraction
import numpy as np


def inverse_square_root(a: np.ndarray) -> np.ndarray:
    values, vectors = np.linalg.eigh((a + a.conj().T) / 2)
    cutoff = 1e-10 * max(1.0, float(values[-1]))
    weights = np.zeros_like(values)
    weights[values > cutoff] = values[values > cutoff] ** -0.5
    return (vectors * weights) @ vectors.conj().T


def check_rank_one(seed: int) -> int:
    rng = np.random.default_rng(seed)
    rows = 4 + seed % 5
    cols = 3 + (2 * seed) % 7
    s = rng.normal(size=(rows, cols)) + 1j * rng.normal(size=(rows, cols))
    functional = rng.normal(size=rows) + 1j * rng.normal(size=rows)
    gram = s.conj().T @ s
    samples = s.conj().T @ functional
    relative = np.outer(samples, samples.conj())
    pinv = np.linalg.pinv(gram, rcond=1e-10)
    root = inverse_square_root(gram)
    whitened = root @ relative @ root
    expected = float(np.real(samples.conj() @ pinv @ samples))
    projected = s @ pinv @ s.conj().T @ functional
    expected_projection = float(np.real(functional.conj() @ projected))
    assert abs(expected - expected_projection) < 2e-7 * max(1.0, expected)
    eig = np.linalg.eigvalsh((whitened + whitened.conj().T) / 2)[-1]
    assert abs(eig - expected) < 2e-7 * max(1.0, expected)
    kernel_projection = np.eye(cols) - pinv @ gram
    assert np.linalg.norm(kernel_projection @ samples) < 2e-7 * max(1.0, np.linalg.norm(samples))
    assert np.linalg.matrix_rank(relative, tol=1e-8) <= 1
    return 4


def density_ratio(q: int) -> float:
    a = q ** -0.5
    b = q ** -1.0
    return ((1 + a) / (1 - a)) ** 12 * ((1 + b) / (1 - b)) ** 8


def main() -> None:
    checks = 0
    for seed in range(1, 65):
        checks += check_rank_one(seed)

    ratios = [density_ratio(q) for q in range(2, 1000)]
    assert all(ratios[i] > ratios[i + 1] for i in range(len(ratios) - 1))
    assert max(ratios) == ratios[0]
    checks += 2 * len(ratios)

    for c in range(0, 20):
        omega = Fraction(277 - 18 * (c + 1), 1108)
        assert (omega > 0) == (c <= 14)
        checks += 1
    assert Fraction(277 - 18 * 15, 1108) == Fraction(7, 1108)
    assert Fraction(277 - 18, 1108) == Fraction(259, 1108)
    checks += 2

    print(f"rank-one Rankin--Selberg period reduction: {checks} checks passed")


if __name__ == "__main__":
    main()
