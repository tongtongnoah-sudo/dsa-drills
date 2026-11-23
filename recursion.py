def sum_list(arr: list[int]) -> int:
    if not arr:  # This is the base case.
        return 0
    else:  # This is the recursive case.
        return arr[0] + sum_list(arr[1:])


def reverse_strings(s: str) -> str:
    if s == "":  # Base case
        return ""
    else:  # Recursive case
        return reverse_strings(s[1:]) + s[0]


def countdown(n: int) -> None:
    if n <= 0:  # Base case
        return None
    else:  # Recursive case
        return countdown(n - 1)


def count_vowels(s: str) -> int:
    vowels = ["a", "e", "i", "o", "u"]
    if s == "":  # Base case
        return 0
    else:  # Recursive case
        return count_vowels(s[1:]) + sum(vowel in s[0] for vowel in vowels)
