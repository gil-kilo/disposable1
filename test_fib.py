from fib import fib, fib_seq


def raises_value_error(func, arg):
    try:
        func(arg)
    except ValueError:
        return True
    return False


def main():
    assert fib(0) == 0
    assert fib(1) == 1
    assert fib(2) == 1
    assert fib(10) == 55

    assert fib_seq(0) == []
    assert fib_seq(5) == [0, 1, 1, 2, 3]

    assert raises_value_error(fib, -1)
    assert raises_value_error(fib_seq, -1)

    print("OK")


if __name__ == "__main__":
    main()
