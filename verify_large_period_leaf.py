from fractions import Fraction


def primes_below(limit):
    out = []
    for n in range(2, limit):
        if all(n % q for q in range(2, int(n**0.5) + 1)):
            out.append(n)
    return out


def deleted_average(interval, p, forms):
    deleted = {
        t
        for t in interval
        if any((u + v * t) % p == 0 for u, v in forms)
    }
    deleted_residues = {
        (-u * pow(v, -1, p)) % p for u, v in forms
    }
    empirical = Fraction(len(interval) - len(deleted), len(interval))
    local_density = Fraction(p - len(deleted_residues), p)
    return empirical - local_density, len(deleted), len(deleted_residues)


def verify():
    cases = 0
    two_form_cases = 0
    for left in range(-8, 9):
        for length in range(1, 13):
            interval = list(range(left, left + length))
            for p in primes_below(47):
                if p <= length:
                    continue
                forms = [
                    (u, v)
                    for u in range(-9, 10)
                    for v in range(-6, 7)
                    if v % p
                ]
                for form in forms:
                    average, roots, residues = deleted_average(
                        interval, p, [form]
                    )
                    assert roots in (0, 1)
                    assert residues == 1
                    assert average == Fraction(1, p) - Fraction(roots, length)
                    cases += 1

                sample = forms[:: max(1, len(forms) // 20)]
                for first in sample:
                    for second in sample:
                        average, roots, residues = deleted_average(
                            interval, p, [first, second]
                        )
                        assert roots <= residues <= 2
                        assert average == Fraction(residues, p) - Fraction(
                            roots, length
                        )
                        two_form_cases += 1
    print(
        f"verified {cases} single-form and {two_form_cases} "
        "two-form large-period leaf identities"
    )


if __name__ == "__main__":
    verify()
