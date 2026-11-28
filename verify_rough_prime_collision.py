import math


def primes_between(left, right):
    return [
        n
        for n in range(max(2, left + 1), right + 1)
        if all(n % q for q in range(2, int(n**0.5) + 1))
    ]


def verify():
    results = []
    for q_scale in (100, 300, 1000, 3000, 10000):
        primes = primes_between(q_scale, 2 * q_scale)
        weights = [math.log(q) ** 2 for q in primes]
        total = sum(weights)
        collision = sum(weight * weight for weight in weights) / (total * total)
        normalized = collision * q_scale / math.log(q_scale)
        assert normalized < 4.0
        results.append((q_scale, collision, normalized))
    rendered = ", ".join(
        f"Q={q}: collision={collision:.3e}, scaled={scaled:.3f}"
        for q, collision, scaled in results
    )
    print(f"verified rough-prime collision scale ({rendered})")


if __name__ == "__main__":
    verify()
