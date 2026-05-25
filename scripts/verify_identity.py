from math import gcd


SMALL_EXAMPLE = (
    2**5 * 17**6,
    7**11,
    2**5 * 3**6 * 7**8,
    3**7 * 13**7,
)

CAMBIE_EXAMPLE = (
    2**8 * 3**10 * 5**7,
    2**12 * 23**6,
    11**5 * 13**5,
    3**7 * 61**5,
)


def factor(n: int) -> dict[int, int]:
    out: dict[int, int] = {}
    d = 2
    while d * d <= n:
        if n % d == 0:
            while n % d == 0:
                out[d] = out.get(d, 0) + 1
                n //= d
        d += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def is_r_powerful(n: int, r: int) -> bool:
    return n > 0 and all(e >= r for e in factor(n).values())


def joint_gcd(values: tuple[int, ...]) -> int:
    g = 0
    for value in values:
        g = gcd(g, value)
    return g


def fifth_power_decomposition(n: int) -> tuple[int, int]:
    coefficient = 1
    base = 1
    for p, e in factor(n).items():
        q, rem = divmod(e, 5)
        coefficient *= p**rem
        base *= p**q
    return coefficient, base


def report(name: str, values: tuple[int, int, int, int]) -> None:
    a, b, c, total = values
    print(name)
    print("=" * len(name))
    print("values:", values)
    print("identity:", a + b + c == total)
    print("5-powerful:", [is_r_powerful(x, 5) for x in values])
    print("joint gcd of summands:", joint_gcd(values[:3]))
    print("factorizations:")
    for x in values:
        print(" ", x, factor(x))
    print("coefficient-times-fifth-powers:")
    for x in values:
        coeff, base = fifth_power_decomposition(x)
        print(f"  {x} = {coeff} * {base}^5")
    print()


def main() -> None:
    report("smaller r=5 example", SMALL_EXAMPLE)
    report("Cambie displayed example", CAMBIE_EXAMPLE)


if __name__ == "__main__":
    main()
