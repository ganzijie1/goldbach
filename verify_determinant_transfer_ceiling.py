from fractions import Fraction


checks = 0

# Use X=2^L and L=2^m.  Then log_2 L=m and X^(-1/2)=2^(-L/2).
# Taking the optimistic jmath=1/32, the linked estimate requires
# k >= 32L/m, while even granting every scale gives only k<=m.
previous_deficit = None
for loglog_scale in range(8, 41, 2):
    log_scale = 2**loglog_scale
    available_k = loglog_scale
    required_k = (32 * log_scale + loglog_scale - 1) // loglog_scale
    assert required_k > available_k

    deficit = Fraction(required_k, available_k)
    if previous_deficit is not None:
        assert deficit > previous_deficit
    previous_deficit = deficit
    checks += 2

    # The moment-root precision E0 must grow like L/(2 log_2 L).
    required_precision = Fraction(log_scale, 2 * loglog_scale)
    assert required_precision > loglog_scale

    # Even using the largest allowed lambda_1=L^(1/2), the normalized
    # collision-rank burden C0*(log L)^2/lambda_1 diverges.
    largest_prime_log_scale = 2 ** (loglog_scale // 2)
    collision_burden = (
        required_precision
        * loglog_scale**2
        / largest_prime_log_scale
    )
    assert collision_burden > 1
    checks += 2

# Formal moment-root conversion: L^(-2 R E0)^(1/(2R))=L^(-E0).
for moment_order in range(1, 200):
    for precision in range(1, 80):
        exponent = Fraction(-2 * moment_order * precision, 2 * moment_order)
        assert exponent == -precision
        checks += 1

print(f"verified {checks} determinant-transfer ceiling identities")
