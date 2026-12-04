from temperature import c_to_f, f_to_c

TOL = 1e-9


def approx(a, b, tol=TOL):
    return abs(a - b) <= tol


assert approx(c_to_f(100), 212)
assert approx(c_to_f(0), 32)
assert approx(f_to_c(32), 0)
assert approx(f_to_c(-40), -40)

for x in (0, 32, 100, -40, 37.5, -273.15, 1000):
    assert approx(f_to_c(c_to_f(x)), x)
    assert approx(c_to_f(f_to_c(x)), x)

print("temperature tests passed")
