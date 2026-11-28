import numpy as np


def inv_mod(matrix: np.ndarray, p: int) -> np.ndarray:
    a, b = (int(matrix[0, 0]), int(matrix[0, 1]))
    c, d = (int(matrix[1, 0]), int(matrix[1, 1]))
    det = (a * d - b * c) % p
    inv = pow(det, -1, p)
    return inv * np.array([[d, -b], [-c, a]], dtype=int) % p


def embed(matrix: np.ndarray, p: int) -> np.ndarray:
    out = np.eye(3, dtype=int)
    out[:2, :2] = matrix % p
    return out % p


def random_gl2(rng: np.random.Generator, p: int) -> np.ndarray:
    while True:
        matrix = rng.integers(0, p, size=(2, 2), dtype=int)
        if round(np.linalg.det(matrix)) % p:
            return matrix


def main() -> None:
    checks = 0
    rng = np.random.default_rng(20261127)
    for p in [3, 5, 7, 11, 13]:
        for _ in range(64):
            h = random_gl2(rng, p)
            g2 = random_gl2(rng, p)
            g3 = rng.integers(0, p, size=(3, 3), dtype=int)
            left_before = embed(inv_mod(g2, p), p) @ g3 % p
            hg2 = h @ g2 % p
            hg3 = embed(h, p) @ g3 % p
            left_after = embed(inv_mod(hg2, p), p) @ hg3 % p
            assert np.array_equal(left_before, left_after)
            checks += 1

    for v in range(0, 41):
        for j in range(0, 41):
            for k in range(0, 81):
                values = [v + j - k, j, 0]
                length = max(values) - min(values)
                formula = j + max(v - k, 0) + max(k - v - j, 0)
                assert length == formula
                if k <= v:
                    assert length == v + j - k
                elif k <= v + j:
                    assert length == j
                else:
                    assert length == k - v
                checks += 2

    print(f"Rankin--Selberg relative Cartan coordinate: {checks} checks passed")


if __name__ == "__main__":
    main()
