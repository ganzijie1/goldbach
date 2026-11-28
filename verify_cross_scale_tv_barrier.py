import math


def feature_lower_sq(N: int, j: int, endpoint: float) -> float:
    alpha = 1.0 / math.log(N)
    X = N**j
    power = 2.0 + 2.0 * alpha
    integral = ((2.25 * X) ** (-power) - (3.0 * X) ** (-power)) / power
    assert endpoint <= 2.25 * X
    return 2.0 * math.pi * endpoint * endpoint * integral


checks = 0
for N in (16, 64, 256, 1024):
    for j in (2, 3, 4):
        X = N**j
        alpha = 1.0 / math.log(N)
        K = X // (4 * N)
        assert K >= X / (8 * N)

        for frac in (1.0, 1.25, 1.5, 1.75, 2.0):
            t = frac * X
            lower = feature_lower_sq(N, j, t)
            scaled = lower * math.exp(2.0 * j)
            assert scaled > 0.01
            checks += 1

        for k in (1, max(1, K // 2), K):
            h = k * N
            assert h <= X / 4
            for frac in (1.0, 1.5, 2.0):
                endpoint = frac * X + h
                lower = feature_lower_sq(N, j, endpoint)
                assert lower * math.exp(2.0 * j) > 0.001
                checks += 1
            denominator_upper = math.sqrt((2 * X) * (2 * X + h))
            line_mass_lower = X / denominator_upper
            assert line_mass_lower >= 1 / math.sqrt(4.5) - 1e-15
            checks += 1

print(f"verified {checks} cross-scale feature and line-mass inequalities")
