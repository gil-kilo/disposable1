"""Small dependency-free prime helpers."""

from __future__ import annotations


def is_prime(n: int) -> bool:
    """Return True if n is a prime number, False otherwise."""
    if n < 2:
        return False
    if n < 4:
        return True
    if n % 2 == 0:
        return False
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def prime_factors(n: int) -> list[int]:
    """Return the prime factors of n >= 2 in ascending order, with multiplicity.

    Raises ValueError for n < 2.
    """
    if n < 2:
        raise ValueError("n must be >= 2")
    factors: list[int] = []
    while n % 2 == 0:
        factors.append(2)
        n //= 2
    d = 3
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 2
    if n > 1:
        factors.append(n)
    return factors


def primes_up_to(limit: int) -> list[int]:
    """Return all primes <= limit in ascending order; [] for limit < 2."""
    if limit < 2:
        return []
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0] = sieve[1] = 0
    p = 2
    while p * p <= limit:
        if sieve[p]:
            sieve[p * p : limit + 1 : p] = bytearray(len(range(p * p, limit + 1, p)))
        p += 1
    return [i for i in range(2, limit + 1) if sieve[i]]
