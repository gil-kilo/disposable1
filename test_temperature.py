from temperature import c_to_f, f_to_c

TOLERANCE = 1e-9


def approx(actual, expected):
    assert abs(actual - expected) <= TOLERANCE, f"expected {expected}, got {actual}"


approx(c_to_f(100), 212)
approx(c_to_f(0), 32)
approx(f_to_c(32), 0)
approx(f_to_c(-40), -40)

for x in (-273.15, -40, -10, 0, 21.5, 37, 100, 1000):
    approx(f_to_c(c_to_f(x)), x)

print("temperature tests passed")
