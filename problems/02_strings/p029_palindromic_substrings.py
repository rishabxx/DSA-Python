"""
Problem 29: Palindromic Substrings (Count)
Difficulty: Medium
Topic: Strings, Expand Around Center
LeetCode: #647

Problem Statement:
    Count how many substrings of s are palindromes.

Example:
    "abc" → 3  (a, b, c)
    "aaa" → 6  (a, a, a, aa, aa, aaa)

Approach: Same expand-around-center trick
    Count +1 each time we successfully expand
    Time:  O(n²)
    Space: O(1)
"""

def count_substrings(s: str) -> int:
    count = 0

    def expand(left: int, right: int) -> None:
        nonlocal count
        while left >= 0 and right < len(s) and s[left] == s[right]:
            count += 1
            left -= 1
            right += 1

    for i in range(len(s)):
        expand(i, i)      # Odd
        expand(i, i + 1)  # Even

    return count


if __name__ == "__main__":
    assert count_substrings("abc") == 3
    assert count_substrings("aaa") == 6
    assert count_substrings("a")   == 1
    print("✅ All tests passed!")
