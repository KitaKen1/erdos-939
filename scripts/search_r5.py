from collections import defaultdict
from math import gcd, isqrt
import sys


CAMBIE_TARGET = 3**7 * 61**5


def primes_upto(n: int) -> list[int]:
    sieve = bytearray(b"\x01") * (n + 1)
    if n >= 0:
        sieve[0:1] = b"\x00"
    if n >= 1:
        sieve[1:2] = b"\x00"
    for p in range(2, isqrt(n) + 1):
        if sieve[p]:
            start = p * p
            sieve[start : n + 1 : p] = b"\x00" * (((n - start) // p) + 1)
    return [i for i, ok in enumerate(sieve) if ok]


def integer_root(n: int, r: int) -> int:
    lo, hi = 0, 1
    while hi**r <= n:
        hi *= 2
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if mid**r <= n:
            lo = mid
        else:
            hi = mid
    return lo


def r_powerfuls(bound: int, r: int) -> list[int]:
    primes = primes_upto(integer_root(bound, r))
    values = {1}

    def rec(start: int, current: int) -> None:
        for i in range(start, len(primes)):
            p = primes[i]
            v = p**r
            if current * v > bound:
                break
            while current * v <= bound:
                nxt = current * v
                values.add(nxt)
                rec(i + 1, nxt)
                v *= p

    rec(0, 1)
    return sorted(values)


def r5_triples_by_pair_sums(bound: int) -> list[tuple[int, int, int, int]]:
    xs = r_powerfuls(bound, 5)
    pairs: dict[int, list[tuple[int, int]]] = defaultdict(list)
    for i, a in enumerate(xs):
        for b in xs[i:]:
            s = a + b
            if s > bound:
                break
            pairs[s].append((a, b))

    out = []
    for total in xs:
        for c in xs:
            if c > total:
                break
            for a, b in pairs.get(total - c, []):
                if b <= c and gcd(gcd(a, b), c) == 1:
                    out.append((a, b, c, total))
    return out


def main() -> None:
    bound = int(sys.argv[1]) if len(sys.argv) > 1 else CAMBIE_TARGET
    print("bound:", bound)
    xs = r_powerfuls(bound, 5)
    print("r=5 powerful count:", len(xs))
    print("solutions:")
    for sol in r5_triples_by_pair_sums(bound):
        print(" ", sol)


if __name__ == "__main__":
    main()
