from itertools import product


def inv(a, q):
    return pow(a, q - 2, q)


def add_shift(dst, src, shift, q):
    for r, value in enumerate(src):
        dst[(r + shift) % q] += value


def canonical(coeffs):
    # For prime q, 1+zeta+...+zeta^(q-1)=0 is the only rational relation.
    base = coeffs[-1]
    return tuple(value - base for value in coeffs[:-1])


def scalar(value, q):
    out = [0] * q
    out[0] = value
    return out


def sigma_table(q, n, lam):
    table = {}
    units = range(1, q)
    for h in product(range(q), repeat=n):
        coeffs = [0] * q
        for u in product(units, repeat=n):
            if sum(h[i] * u[i] for i in range(n)) % q == (-lam) % q:
                phase = sum(inv(x, q) for x in u) % q
                coeffs[phase] += 1
        table[h] = coeffs
    return table


def fourier_from_sigma(table, q, n, v):
    out = [0] * q
    for h, coeffs in table.items():
        shift = sum(h[i] * v[i] for i in range(n)) % q
        add_shift(out, coeffs, shift, q)
    return out


def predicted_fourier(q, n, lam, v):
    if all(x != 0 for x in v):
        reciprocal_sum = sum(inv(x, q) for x in v) % q
        value = q ** (n - 1) * ((q - 1) if reciprocal_sum == lam else -1)
        return scalar(value, q)
    if all(x == 0 for x in v):
        return scalar(((-1) ** n) * q ** (n - 1), q)
    return [0] * q


def norm_squared_coeffs(coeffs, q):
    # Exact coefficient vector for |sum_r c_r zeta^r|^2.
    corr = [0] * q
    for r, a in enumerate(coeffs):
        for s, b in enumerate(coeffs):
            corr[(r - s) % q] += a * b
    return corr


def add_vectors(left, right):
    return [a + b for a, b in zip(left, right)]


def integer_value(coeffs):
    reduced = canonical(coeffs)
    assert all(x == 0 for x in reduced[1:])
    return reduced[0]


checks = 0

# Check the one-coordinate transform exactly in Q(zeta_q).
for q in (3, 5, 7, 11):
    for t in range(q):
        for v in range(q):
            actual = [0] * q
            for h in range(q):
                for x in range(1, q):
                    phase = (inv(x, q) + h * (t * x + v)) % q
                    actual[phase] += 1
            if t != 0 and v != 0:
                expected = [0] * q
                expected[(-t * inv(v, q)) % q] = q
            elif t == 0 and v == 0:
                expected = scalar(-q, q)
            else:
                expected = [0] * q
            assert canonical(actual) == canonical(expected)
            checks += 1

# Exhaustive full-transform checks at several dimensions.
cases = ((3, 2), (5, 2), (7, 2), (3, 3), (5, 3), (3, 4))
for q, n in cases:
    lam = 1
    table = sigma_table(q, n, lam)
    for v in product(range(q), repeat=n):
        actual = fourier_from_sigma(table, q, n, v)
        expected = predicted_fourier(q, n, lam, v)
        assert canonical(actual) == canonical(expected)
        checks += 1

    incidence = sum(
        1
        for v in product(range(1, q), repeat=n)
        if sum(inv(x, q) for x in v) % q == lam
    )
    expected_incidence = ((q - 1) ** n - (-1) ** n) // q
    assert incidence == expected_incidence
    checks += 1

    dual_energy_coeffs = [0] * q
    for v in product(range(q), repeat=n):
        dual_energy_coeffs = add_vectors(
            dual_energy_coeffs,
            norm_squared_coeffs(predicted_fourier(q, n, lam, v), q),
        )
    dual_energy = integer_value(dual_energy_coeffs)
    predicted_energy = q ** (2 * n - 2) * (
        incidence * (q - 1) ** 2 + ((q - 1) ** n - incidence) + 1
    )
    assert dual_energy == predicted_energy

    primal_energy_coeffs = [0] * q
    for value in table.values():
        primal_energy_coeffs = add_vectors(
            primal_energy_coeffs, norm_squared_coeffs(value, q)
        )
    primal_energy = integer_value(primal_energy_coeffs)
    assert dual_energy == q**n * primal_energy
    checks += 2

print(f"Constrained-Kloosterman additive-dual checks passed: {checks:,}")
