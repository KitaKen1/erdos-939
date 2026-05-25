# Erdős Problems #939: exploratory search notes for the `r = 5` case

This repository records a small computational check related to [Erdős Problems #939](https://www.erdosproblems.com/939), specifically the `r = 5` case.

The main identity verified here is

```text
2^5 17^6 + 7^11 + 2^5 3^6 7^8 = 3^7 13^7.
```

Equivalently,

```text
772402208 + 1977326743 + 134481277728 = 137231006679.
```

Each of the three summands and the sum is `5`-powerful, and the three summands have joint gcd `1`.

Important caveat: this is an exploratory search note, not a proof of completeness and not a novelty claim. I have not done a literature search deep enough to claim that this identity is new.

## Why it is mildly interesting

The Erdős Problems page already records a `r = 5` example found by Cambie:

```text
2^8 3^10 5^7 + 2^12 23^6 + 11^5 13^5 = 3^7 61^5.
```

The example in this repository is interesting in a modest, computational sense:

- It is smaller: the right-hand side is about `1.37e11`, compared with Cambie's displayed example at about `1.85e12`.
- It uses only small primes: `{2,3,7,13,17}`.
- It has a compact coefficient-times-fifth-powers form:

```text
17 * 34^5 + 7 * 49^5 + 1029 * 42^5 = 1521 * 39^5.
```

For comparison, Cambie's displayed example can be written as

```text
200 * 90^5 + 92 * 92^5 + 143^5 = 9 * 183^5.
```

This may make the smaller identity useful as a compact test case for further searches or formal verification. Again, no claim of novelty is made here.

## Definitions

A positive integer `n` is `r`-powerful if every prime `p` dividing `n` satisfies `p^r | n`.

For the identity above, the factorizations are:

```text
772402208    = 2^5 * 17^6
1977326743   = 7^11
134481277728 = 2^5 * 3^6 * 7^8
137231006679 = 3^7 * 13^7
```

Thus every prime exponent is at least `5`, and

```text
gcd(2^5 17^6, 7^11, 2^5 3^6 7^8) = 1.
```

The summands are not pairwise coprime. They are jointly coprime, matching the interpretation used in the exploratory notes for this problem.

## Contents

- `scripts/verify_identity.py`: verifies the identity, factorizations, `5`-powerful property, and joint gcd.
- `scripts/search_r5.py`: Python pair-sum search up to a moderate bound; by default, up to Cambie's displayed target.
- `scripts/search_r5_fast.cpp`: faster C++ pair-sum search used for the `10^16` bound.
- `scripts/template_search.py`: checks the small special template containing the compact example.
- `results/`: sample outputs from the scripts.

## Reproduce

Verify the identity:

```sh
python3 scripts/verify_identity.py
```

Run the Python search up to Cambie's displayed target:

```sh
python3 scripts/search_r5.py
```

Run the faster C++ search up to `10^16`:

```sh
clang++ -std=c++17 -O3 scripts/search_r5_fast.cpp -o /tmp/search_r5_fast
/tmp/search_r5_fast 10000000000000000
```

Run the template search:

```sh
python3 scripts/template_search.py
```

## Search result summary

The pair-sum search found the following two joint-coprime `r = 5` triples up to `10^16`:

```text
(772402208, 1977326743, 134481277728, 137231006679)
(59797108943, 606355001344, 1180980000000, 1847132110287)
```

The second identity is Cambie's displayed example, with summands ordered increasingly.

This bounded search result is not a proof that these are the only examples.

## AI usage disclosure

The numerical search and verification were carried out with assistance from Codex 5.5 using xhigh reasoning.

## References

- [Erdős Problems #939](https://www.erdosproblems.com/939)
- [Erdős Problems #939 discussion thread](https://www.erdosproblems.com/forum/thread/939)

This exploratory search was informed by the discussion on the #939 forum thread, especially the distinction between jointly coprime and pairwise coprime summands and the examples discussed there.
