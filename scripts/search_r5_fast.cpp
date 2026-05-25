#include <algorithm>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <set>
#include <vector>

using u64 = unsigned long long;
using u128 = __uint128_t;

static u64 ipow(u64 a, int e) {
  u128 out = 1;
  for (int i = 0; i < e; ++i) out *= a;
  return (u64)out;
}

static std::vector<int> primes_upto(int n) {
  std::vector<bool> sieve(n + 1, true);
  if (n >= 0) sieve[0] = false;
  if (n >= 1) sieve[1] = false;
  for (int p = 2; (long long)p * p <= n; ++p) {
    if (!sieve[p]) continue;
    for (long long q = 1LL * p * p; q <= n; q += p) sieve[(int)q] = false;
  }
  std::vector<int> ps;
  for (int i = 2; i <= n; ++i)
    if (sieve[i]) ps.push_back(i);
  return ps;
}

static u64 integer_root(u64 n, int r) {
  u64 lo = 1, hi = 1;
  while ((u128)ipow(hi, r) <= n) hi *= 2;
  while (lo + 1 < hi) {
    u64 mid = lo + (hi - lo) / 2;
    if ((u128)ipow(mid, r) <= n)
      lo = mid;
    else
      hi = mid;
  }
  return lo;
}

static void gen_rec(const std::vector<int>& ps, int start, u64 cur, u64 bound,
                    std::set<u64>& out) {
  for (int i = start; i < (int)ps.size(); ++i) {
    u64 p = (u64)ps[i];
    u128 v = ipow(p, 5);
    if ((u128)cur * v > bound) break;
    while ((u128)cur * v <= bound) {
      u64 nxt = (u64)((u128)cur * v);
      out.insert(nxt);
      gen_rec(ps, i + 1, nxt, bound, out);
      v *= p;
    }
  }
}

static std::vector<u64> r5_powerfuls(u64 bound) {
  auto root = integer_root(bound, 5);
  auto ps = primes_upto((int)root);
  std::set<u64> vals;
  vals.insert(1);
  gen_rec(ps, 0, 1, bound, vals);
  return std::vector<u64>(vals.begin(), vals.end());
}

static void factor_print(u64 n) {
  std::cout << "{";
  bool first = true;
  for (u64 d = 2; d * d <= n; ++d) {
    if (n % d) continue;
    int e = 0;
    while (n % d == 0) {
      n /= d;
      ++e;
    }
    if (!first) std::cout << ", ";
    first = false;
    std::cout << d << ":" << e;
  }
  if (n > 1) {
    if (!first) std::cout << ", ";
    std::cout << n << ":1";
  }
  std::cout << "}";
}

int main(int argc, char** argv) {
  u64 bound = 10000000000000000ULL;
  if (argc > 1) bound = std::stoull(argv[1]);

  auto xs = r5_powerfuls(bound);
  std::cerr << "r=5 powerful count up to " << bound << ": " << xs.size() << "\n";

  std::vector<u64> pair_sums;
  pair_sums.reserve(xs.size() * (xs.size() + 1) / 2);
  for (size_t i = 0; i < xs.size(); ++i) {
    for (size_t j = i; j < xs.size(); ++j) {
      u128 s = (u128)xs[i] + xs[j];
      if (s > bound) break;
      pair_sums.push_back((u64)s);
    }
  }
  std::sort(pair_sums.begin(), pair_sums.end());
  pair_sums.erase(std::unique(pair_sums.begin(), pair_sums.end()), pair_sums.end());
  std::cerr << "unique pair sums: " << pair_sums.size() << "\n";

  int found = 0;
  for (u64 total : xs) {
    for (u64 c : xs) {
      if (c > total) break;
      u64 rem = total - c;
      if (!std::binary_search(pair_sums.begin(), pair_sums.end(), rem)) continue;
      size_t lo = std::upper_bound(xs.begin(), xs.end(), c) - xs.begin();
      for (size_t i = 0; i < lo; ++i) {
        u64 a = xs[i];
        if (a > rem) break;
        if (!std::binary_search(xs.begin() + i, xs.begin() + lo, rem - a)) continue;
        u64 b = rem - a;
        if (a > b || b > c) continue;
        if (std::gcd(std::gcd(a, b), c) != 1) continue;
        std::cout << "(" << a << ", " << b << ", " << c << ", " << total << ")\n";
        std::cout << "  ";
        factor_print(a);
        std::cout << " ";
        factor_print(b);
        std::cout << " ";
        factor_print(c);
        std::cout << " ";
        factor_print(total);
        std::cout << "\n";
        ++found;
      }
    }
  }
  std::cerr << "found: " << found << "\n";
}
