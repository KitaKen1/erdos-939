from typing import Optional


def is_power(n: int, exponent: int) -> Optional[int]:
    if n <= 0:
        return None
    lo, hi = 1, 1
    while hi**exponent < n:
        hi *= 2
    while lo <= hi:
        mid = (lo + hi) // 2
        value = mid**exponent
        if value == n:
            return mid
        if value < n:
            lo = mid + 1
        else:
            hi = mid - 1
    return None


def search_template(
    dmax: int = 7,
    xmax: int = 80,
    ymax: int = 80,
    zmax: int = 40,
    wmax: int = 120,
) -> list[tuple[int, int, int, int, int]]:
    """Search d^5*x^6 + y^11 + d^5*z^6*y^8 = z^7*w^7."""
    out = []
    for d in range(1, dmax + 1):
        d5 = d**5
        for z in range(1, zmax + 1):
            z7 = z**7
            for y in range(1, ymax + 1):
                fixed = y**11 + d5 * z**6 * y**8
                for w in range(1, wmax + 1):
                    value = z7 * w**7 - fixed
                    if value <= 0 or value % d5:
                        continue
                    x = is_power(value // d5, 6)
                    if x is not None and x <= xmax:
                        out.append((d, x, y, z, w))
    return out


def main() -> None:
    print("solutions to d^5*x^6 + y^11 + d^5*z^6*y^8 = z^7*w^7:")
    for sol in search_template():
        print(" ", sol)


if __name__ == "__main__":
    main()
