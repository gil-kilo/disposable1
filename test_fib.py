from fib import fib, fib_seq


def main():
    assert fib(0) == 0
    assert fib(1) == 1
    assert fib(10) == 55
    assert fib_seq(5) == [0, 1, 1, 2, 3]
    assert fib_seq(0) == []

    try:
        fib(-1)
    except ValueError:
        pass
    else:
        raise AssertionError("fib(-1) should raise ValueError")

    try:
        fib_seq(-1)
    except ValueError:
        pass
    else:
        raise AssertionError("fib_seq(-1) should raise ValueError")


if __name__ == "__main__":
    main()
