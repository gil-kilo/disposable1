def is_leap_year(year: int) -> bool:
    if isinstance(year, bool) or not isinstance(year, int):
        raise ValueError("year must be an integer")
    if year < 1:
        raise ValueError("year must be at least 1")
    if year % 400 == 0:
        return True
    if year % 100 == 0:
        return False
    return year % 4 == 0
