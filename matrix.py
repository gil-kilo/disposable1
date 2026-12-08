"""Basic matrix operations on lists of lists (pure Python, no numpy)."""


def _check_rectangular(m):
    if not isinstance(m, list):
        raise ValueError("matrix must be a list of lists")
    if not m:
        return
    for row in m:
        if not isinstance(row, list):
            raise ValueError("matrix must be a list of lists")
    width = len(m[0])
    for row in m:
        if len(row) != width:
            raise ValueError("matrix rows must have equal length")


def transpose(m):
    """Return the transpose of matrix m."""
    _check_rectangular(m)
    if not m:
        return []
    return [list(col) for col in zip(*m)]


def add(a, b):
    """Return the element-wise sum of matrices a and b."""
    _check_rectangular(a)
    _check_rectangular(b)
    if len(a) != len(b):
        raise ValueError("matrices must have the same number of rows")
    if not a:
        if not b:
            return []
        raise ValueError("matrices must have compatible dimensions")
    width = len(a[0])
    if any(len(row) != width for row in b):
        raise ValueError("matrices must have compatible dimensions")
    return [[x + y for x, y in zip(row_a, row_b)] for row_a, row_b in zip(a, b)]


def multiply(a, b):
    """Return the matrix product of a and b."""
    _check_rectangular(a)
    _check_rectangular(b)
    if not a or not b:
        raise ValueError("cannot multiply empty matrices")
    a_cols = len(a[0])
    b_rows = len(b)
    if a_cols != b_rows:
        raise ValueError("incompatible dimensions for matrix multiplication")
    b_t = transpose(b)
    return [[sum(x * y for x, y in zip(row, col)) for col in b_t] for row in a]
