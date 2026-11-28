from fractions import Fraction


def identity(dimension):
    return [
        [Fraction(int(i == j), 1) for j in range(dimension)]
        for i in range(dimension)
    ]


def trace(matrix):
    return sum(matrix[i][i] for i in range(len(matrix)))


def purity(matrix):
    dimension = len(matrix)
    return sum(
        matrix[i][j] * matrix[j][i]
        for i in range(dimension)
        for j in range(dimension)
    )


def depolarize(matrix, contraction):
    dimension = len(matrix)
    mass = trace(matrix)
    return [
        [
            contraction * matrix[i][j]
            + (1 - contraction)
            * mass
            * Fraction(int(i == j), dimension)
            for j in range(dimension)
        ]
        for i in range(dimension)
    ]


checks = 0
for dimension in range(2, 13):
    stationary = [
        [Fraction(int(i == j), dimension) for j in range(dimension)]
        for i in range(dimension)
    ]
    pure = [[Fraction(0, 1) for _ in range(dimension)] for _ in range(dimension)]
    pure[0][0] = Fraction(1, 1)

    for numerator in range(0, 10):
        contraction = Fraction(numerator, 10)
        state = pure
        for steps in range(0, 13):
            expected_defect = (
                contraction ** (2 * steps)
                * Fraction(dimension - 1, dimension)
            )
            assert trace(state) == 1
            assert purity(state) - Fraction(1, dimension) == expected_defect

            centered = [
                [state[i][j] - stationary[i][j] for j in range(dimension)]
                for i in range(dimension)
            ]
            assert purity(centered) == expected_defect
            checks += 3
            state = depolarize(state, contraction)

# For lambda=1/2 and X=2^m, polynomial accuracy 1/X requires 2t>=m.
for exponent in range(1, 101):
    minimum_steps = (exponent + 1) // 2
    assert Fraction(1, 2) ** (2 * minimum_steps) <= Fraction(1, 2**exponent)
    if minimum_steps:
        assert Fraction(1, 2) ** (2 * (minimum_steps - 1)) > Fraction(
            1, 2**exponent
        )
    checks += 2

# t=log_2 log_2 X gives only a power of log X, not a power of X.
for loglog_scale in range(3, 13):
    exponent = 2**loglog_scale
    log_depth_error = Fraction(1, 2) ** (2 * loglog_scale)
    polynomial_target = Fraction(1, 2**exponent)
    assert log_depth_error > polynomial_target
    assert log_depth_error / polynomial_target == 2 ** (
        exponent - 2 * loglog_scale
    )
    checks += 2

# The 2R-th root of L^(-2 R E0) is exactly L^(-E0).  If X=L^m,
# matching X^(-R) at moment level forces E0=m/2 rather than a fixed value.
for moment_order in range(1, 101):
    for fixed_saving in range(1, 31):
        moment_exponent = -2 * moment_order * fixed_saving
        rooted_exponent = Fraction(moment_exponent, 2 * moment_order)
        assert rooted_exponent == -fixed_saving
        checks += 1

    for scale_exponent in range(2, 42, 2):
        required_saving = scale_exponent // 2
        log_moment_exponent = -2 * moment_order * required_saving
        x_moment_exponent = -scale_exponent * moment_order
        assert log_moment_exponent == x_moment_exponent
        checks += 1

assert identity(1) == [[Fraction(1, 1)]]
checks += 1

print(f"verified {checks} quantum-expander purity identities")
