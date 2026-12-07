from primes import is_prime, primes_up_to

assert is_prime(2) is True
assert is_prime(1) is False
assert is_prime(0) is False
assert is_prime(97) is True
assert is_prime(100) is False

assert primes_up_to(20) == [2, 3, 5, 7, 11, 13, 17, 19]
assert primes_up_to(1) == []

assert primes_up_to(200) == [n for n in range(201) if is_prime(n)]

print("test_primes: OK")
