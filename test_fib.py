from fib import fib, fib_seq

assert fib(0) == 0
assert fib(1) == 1
assert fib(2) == 1
assert fib(10) == 55

assert fib_seq(0) == []
assert fib_seq(1) == [0]
assert fib_seq(5) == [0, 1, 1, 2, 3]
assert fib_seq(8) == [0, 1, 1, 2, 3, 5, 8, 13]

for n in (-1, -5):
    try:
        fib(n)
    except ValueError:
        pass
    else:
        raise AssertionError("fib(%d) did not raise ValueError" % n)

    try:
        fib_seq(n)
    except ValueError:
        pass
    else:
        raise AssertionError("fib_seq(%d) did not raise ValueError" % n)

print("fib tests passed")
