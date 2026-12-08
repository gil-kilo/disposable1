VOWELS = "aeiou"


def count_vowels(s: str) -> int:
    return sum(1 for c in s.lower() if c in VOWELS)


def remove_vowels(s: str) -> str:
    return "".join(c for c in s if c.lower() not in VOWELS)
