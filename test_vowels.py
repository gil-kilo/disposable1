from vowels import count_vowels, remove_vowels

assert count_vowels("Hello World") == 3
assert count_vowels("xyz") == 0
assert count_vowels("AEIOU") == 5
assert remove_vowels("Hello World") == "Hll Wrld"

print("All vowel tests passed")
