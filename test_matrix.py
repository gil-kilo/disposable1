from matrix import add, multiply, transpose


def _expect_value_error(fn, *args):
    try:
        fn(*args)
    except ValueError:
        return
    raise AssertionError("expected ValueError")


def main():
    assert transpose([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]]
    assert add([[1, 2]], [[3, 4]]) == [[4, 6]]
    assert multiply([[1, 2], [3, 4]], [[5, 6], [7, 8]]) == [[19, 22], [43, 50]]

    _expect_value_error(add, [[1, 2]], [[3, 4, 5]])
    _expect_value_error(add, [[1, 2]], [[3, 4], [5, 6]])
    _expect_value_error(multiply, [[1, 2], [3, 4]], [[1, 2, 3]])
    _expect_value_error(transpose, [[1, 2], [3]])
    print("tests passed")


if __name__ == "__main__":
    main()
