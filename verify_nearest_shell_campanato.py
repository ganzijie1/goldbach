import math
import random

import numpy as np


Q = 2.0 ** -0.5
C_MEAN = (1.0 + Q) / (1.0 - Q)
C_NS = math.sqrt(2.0 + C_MEAN ** 2)


def shell_statistics(values, pweights, qweights):
    p = pweights / np.sum(pweights)
    q = qweights / np.sum(qweights)
    a = float(np.dot(p, values))
    b = float(np.dot(q, values))
    v = float(np.dot(p, (values - a) ** 2))
    w = float(np.dot(q, (values - b) ** 2))
    return a, b, v, w


def check_paths(rng, trials=24000):
    checks = 0
    for _ in range(trials):
        shell_count = rng.randint(2, 12)
        a, b, v, w = [], [], [], []
        shell_values = []
        shell_p = []
        shell_q = []
        for k in range(shell_count):
            count = rng.randint(2, 7)
            scale = 2.0 ** (-k / 2.0)
            center = rng.normalvariate(0, 1) * scale
            values = np.array([center + rng.normalvariate(0, 0.5) * scale
                               for _ in range(count)])
            pweights = np.array([rng.uniform(0.1, 2.0) for _ in range(count)])
            qweights = np.array([rng.uniform(0.1, 2.0) for _ in range(count)])
            ak, bk, vk, wk = shell_statistics(values, pweights, qweights)
            a.append(ak)
            b.append(bk)
            v.append(vk)
            w.append(wk)
            shell_values.append(values)
            shell_p.append(pweights / np.sum(pweights))
            shell_q.append(qweights / np.sum(qweights))

        omega = np.zeros((shell_count, shell_count))
        for k in range(shell_count):
            for ell in range(k, shell_count):
                direct = 0.0
                for i, x in enumerate(shell_values[k]):
                    for j, y in enumerate(shell_values[ell]):
                        direct += (shell_p[k][i] * shell_q[ell][j]
                                   * (x - y) ** 2)
                formula = v[k] + w[ell] + (a[k] - b[ell]) ** 2
                assert abs(direct - formula) <= 2e-11 * max(1.0, formula)
                omega[k, ell] = math.sqrt(max(formula, 0.0))
                checks += 1

        epsilon = max(2.0 ** (k / 2.0) * omega[k, ell]
                      for k in range(shell_count)
                      for ell in range(k, shell_count))
        delta = max(
            max(2.0 ** (k / 2.0) * omega[k, k]
                for k in range(shell_count)),
            max(2.0 ** (k / 2.0) * omega[k, k + 1]
                for k in range(shell_count - 1)))
        assert delta <= epsilon + 1e-10
        assert epsilon <= C_NS * delta + 1e-10
        checks += 2

        for ell in range(1, shell_count):
            for k in range(ell):
                telescoped = sum(a[j] - b[j + 1] for j in range(k, ell))
                telescoped += sum(b[j] - a[j] for j in range(k + 1, ell))
                assert abs((a[k] - b[ell]) - telescoped) < 1e-10
                assert abs(a[k] - b[ell]) <= (C_MEAN * delta
                                               * 2.0 ** (-k / 2.0) + 1e-10)
                checks += 2
    return checks


def check_stress_paths():
    checks = 0
    for shell_count in (2, 4, 8, 16, 32):
        for mode in ("constant", "alternating", "ramp", "jump"):
            a, b, v, w = [], [], [], []
            for k in range(shell_count):
                scale = 2.0 ** (-k / 2.0)
                if mode == "constant":
                    center = 3.0
                elif mode == "alternating":
                    center = (-1.0) ** k * scale
                elif mode == "ramp":
                    center = k * scale
                else:
                    center = 5.0 * scale if k == shell_count // 2 else 0.0
                a.append(center)
                b.append(center)
                v.append(0.0)
                w.append(0.0)
            omega = np.zeros((shell_count, shell_count))
            for k in range(shell_count):
                for ell in range(k, shell_count):
                    omega[k, ell] = abs(a[k] - b[ell])
            epsilon = max(2.0 ** (k / 2.0) * omega[k, ell]
                          for k in range(shell_count)
                          for ell in range(k, shell_count))
            adjacent = [2.0 ** (k / 2.0) * omega[k, k]
                        for k in range(shell_count)]
            adjacent += [2.0 ** (k / 2.0) * omega[k, k + 1]
                         for k in range(shell_count - 1)]
            delta = max(adjacent)
            assert epsilon <= C_NS * delta + 1e-10
            checks += 1
    return checks


def main():
    rng = random.Random(20261127)
    checks = check_paths(rng)
    checks += check_stress_paths()
    print(f"Nearest-shell Campanato collapse: {checks:,} checks passed")


if __name__ == "__main__":
    main()
