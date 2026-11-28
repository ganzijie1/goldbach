from fractions import Fraction as F
import random


def determinant(a, b, c, d):
    return a * d - b * c


def kernel(fx, fy, x_pos, y_pos):
    return fx - fy if y_pos < x_pos else F(0)


def sample(rng, n):
    # Rows are at even coordinates, sources at odd coordinates; no ties.
    x_pos = [2 * i for i in range(n)]
    y_pos = [2 * i + 1 for i in range(n)]
    fx = [F(rng.randint(-8, 8), rng.randint(1, 6)) for _ in range(n)]
    fy = [F(rng.randint(-8, 8), rng.randint(1, 6)) for _ in range(n)]
    r = [F(rng.randint(1, 10), rng.randint(1, 6)) for _ in range(n)]
    s = [F(rng.randint(1, 10), rng.randint(1, 6)) for _ in range(n)]
    return x_pos, y_pos, fx, fy, r, s


def full_minor_energy(data):
    x_pos, y_pos, fx, fy, r, s = data
    n = len(fx)
    total = F(0)
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(n):
                for ell in range(k + 1, n):
                    det = determinant(
                        kernel(fx[i], fy[k], x_pos[i], y_pos[k]),
                        kernel(fx[i], fy[ell], x_pos[i], y_pos[ell]),
                        kernel(fx[j], fy[k], x_pos[j], y_pos[k]),
                        kernel(fx[j], fy[ell], x_pos[j], y_pos[ell]),
                    )
                    total += r[i] * r[j] * s[k] * s[ell] * det * det
    return total


def order_energies(data):
    x_pos, y_pos, fx, fy, r, s = data
    n = len(fx)
    separated = F(0)
    nested = F(0)
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(n):
                for ell in range(k + 1, n):
                    weight = r[i] * r[j] * s[k] * s[ell]
                    if y_pos[ell] < x_pos[i]:
                        value = (fx[j] - fx[i]) * (fy[ell] - fy[k])
                        separated += weight * value * value
                    elif (y_pos[k] < x_pos[i] < y_pos[ell] < x_pos[j]):
                        value = (fx[i] - fy[k]) * (fx[j] - fy[ell])
                        nested += weight * value * value
    return separated, nested


def collapsed_energies(data):
    x_pos, y_pos, fx, fy, r, s = data
    n = len(fx)
    separated = F(0)
    for i in range(n):
        lower = F(0)
        for k in range(n):
            for ell in range(k + 1, n):
                if y_pos[ell] < x_pos[i]:
                    lower += (s[k] * s[ell]
                              * (fy[ell] - fy[k]) ** 2)
        upper = sum(r[j] * (fx[j] - fx[i]) ** 2
                    for j in range(i + 1, n))
        separated += r[i] * lower * upper

    p = []
    for i in range(n):
        p.append(sum(s[k] * (fx[i] - fy[k]) ** 2
                     for k in range(n) if y_pos[k] < x_pos[i]))
    nested = F(0)
    for ell in range(n):
        q = sum(r[j] * (fx[j] - fy[ell]) ** 2
                for j in range(n) if x_pos[j] > y_pos[ell])
        prefix = sum(r[i] * p[i] for i in range(n)
                     if x_pos[i] < y_pos[ell])
        nested += s[ell] * q * prefix
    return separated, nested


def check_order_types(rng, trials=5000):
    checks = 0
    for _ in range(trials):
        n = rng.randint(2, 7)
        data = sample(rng, n)
        full = full_minor_energy(data)
        separated, nested = order_energies(data)
        csep, cnest = collapsed_energies(data)
        assert full == separated + nested
        assert separated == csep
        assert nested == cnest
        assert separated >= 0 and nested >= 0
        checks += 5
    return checks


def main():
    rng = random.Random(20261127)
    checks = check_order_types(rng)
    print(f"complete Volterra exterior: {checks:,} exact checks passed")


if __name__ == "__main__":
    main()
