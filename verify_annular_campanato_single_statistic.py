import math
import random

import numpy as np


def weighted_stats(values, weights):
    probability = weights / np.sum(weights)
    mean = float(np.dot(probability, values))
    variance = float(np.dot(probability, (values - mean) ** 2))
    return probability, mean, variance


def check_random(rng, trials=30000):
    checks = 0
    base_nodes, base_weights = np.polynomial.legendre.leggauss(8)
    for _ in range(trials):
        k = rng.randint(0, 40)
        a = 2.0 ** (-k - 2)
        count_left = 8
        count_right = 8
        # I_(k+1)=(a/2,a], I_k=(a,2a].
        nodes_left, weights_left = base_nodes, base_weights
        nodes_right, weights_right = base_nodes, base_weights
        left = 0.75 * a + 0.25 * a * nodes_left
        right = 1.5 * a + 0.5 * a * nodes_right
        weights_left = 0.25 * a * weights_left
        weights_right = 0.5 * a * weights_right
        u = np.concatenate([left, right])
        quadrature = np.concatenate([weights_left, weights_right])
        s = math.exp(-2.0) * (1.0 - u) ** -3.0 * quadrature
        r = math.exp(-2.0) * u ** -3.0 * quadrature
        values = np.array([rng.normalvariate(0, 1) * math.sqrt(x)
                           for x in u])

        left_idx = np.arange(count_left)
        right_idx = np.arange(count_left, count_left + count_right)
        m_prob, m_mean, z2 = weighted_stats(values, s)
        p_prob, a_mean, v = weighted_stats(values[right_idx], r[right_idx])
        qk_prob, b_mean, w = weighted_stats(values[right_idx], s[right_idx])
        qn_prob, bn_mean, wn = weighted_stats(values[left_idx], s[left_idx])

        # Verify the normalized Radon-density comparisons on a common
        # Gauss--Legendre discretization of the base interval measure.
        ratio_p = ((r[right_idx] / np.sum(r[right_idx]))
                   / (s[right_idx] / np.sum(s)))
        ratio_qk = ((s[right_idx] / np.sum(s[right_idx]))
                    / (s[right_idx] / np.sum(s)))
        ratio_qn = ((s[left_idx] / np.sum(s[left_idx]))
                    / (s[left_idx] / np.sum(s)))
        assert np.max(ratio_p) <= 32.0 + 1e-9
        assert np.max(ratio_qk) <= 1.5 + 1e-9
        assert np.max(ratio_qn) <= 12.0 + 1e-9

        omega_kk2 = v + w + (a_mean - b_mean) ** 2
        omega_kn2 = v + wn + (a_mean - bn_mean) ** 2
        assert omega_kk2 <= 160.0 * z2 + 1e-9
        assert omega_kn2 <= 152.0 * z2 + 1e-9

        pair_variance = 0.5 * sum(
            m_prob[i] * m_prob[j] * (values[i] - values[j]) ** 2
            for i in range(len(u)) for j in range(len(u)))
        assert abs(pair_variance - z2) <= 2e-11 * max(1.0, z2)

        # Mixture formula and the convenient reverse bound.
        theta = float(np.sum(s[right_idx]) / np.sum(s))
        mixture = (theta * w + (1.0 - theta) * wn
                   + theta * (1.0 - theta) * (b_mean - bn_mean) ** 2)
        assert abs(mixture - z2) <= 2e-11 * max(1.0, z2)
        delta_local = max(math.sqrt(max(omega_kk2, 0.0)),
                          math.sqrt(max(omega_kn2, 0.0)))
        assert math.sqrt(max(z2, 0.0)) <= 2.0 * delta_local + 1e-9
        checks += 9
    return checks


def check_stress():
    checks = 0
    for k in range(12):
        a = 2.0 ** (-k - 2)
        u = np.linspace(0.5 * a, 2.0 * a, 24)
        s = math.exp(-2.0) * (1.0 - u) ** -3.0
        paths = [
            np.ones(len(u)),
            np.sqrt(u),
            u,
            np.array([(-1.0) ** j * math.sqrt(x) for j, x in enumerate(u)]),
            np.array([8.0 * math.sqrt(x) if j == 12 else 0.0
                      for j, x in enumerate(u)]),
        ]
        for values in paths:
            probability, _, variance = weighted_stats(values, s)
            pair = 0.5 * sum(
                probability[i] * probability[j] * (values[i] - values[j]) ** 2
                for i in range(len(u)) for j in range(len(u)))
            assert abs(pair - variance) < 1e-10
            checks += 1
    return checks


def main():
    rng = random.Random(20261127)
    checks = check_random(rng)
    checks += check_stress()
    print(f"Annular Campanato single statistic: {checks:,} checks passed")


if __name__ == "__main__":
    main()
