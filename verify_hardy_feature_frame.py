import math


def gram(s, t, n):
    total = 0.0
    maximum = max(s, t)
    for gamma in (1.0 / math.log(n), 0.125):
        total += (
            maximum ** (-2.0 - 2.0 * gamma)
            - n ** (-2.0 - 2.0 * gamma)
        ) / (2.0 + 2.0 * gamma)
    return 2.0 * math.pi * math.sqrt(s * t) * total


def verify():
    results = []
    for n in (64, 128, 256, 512, 1024, 2048):
        largest = 0.0
        for s in range(1, n):
            row_sum = sum(gram(s, t, n) for t in range(1, n))
            largest = max(largest, row_sum)
        results.append((n, largest))
        assert largest < 20.0
    rendered = ", ".join(f"N={n}: {value:.6f}" for n, value in results)
    print(f"verified uniform Hardy Gram row sums ({rendered})")


if __name__ == "__main__":
    verify()
