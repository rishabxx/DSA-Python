"""
Problem 22: Valid Palindrome
Difficulty: Easy
Topic: Strings, Two Pointers
LeetCode: #125

Problem Statement:
    A phrase is a palindrome if, after converting all uppercase letters to lowercase
    and removing all non-alphanumeric characters, it reads the same forwards and backwards.

Example:
    "A man, a plan, a canal: Panama" → True
    "race a car"                      → False

Approach: Two Pointers (in-place, no extra space for cleaned string)
    Time:  O(n)
    Space: O(1)
"""

def is_palindrome(s: str) -> bool:
    left, right = 0, len(s) - 1

    while left < right:
        # Skip non-alphanumeric
        while left < right and not s[left].isalnum():
            left += 1
        while left < right and not s[right].isalnum():
            right -= 1

        if s[left].lower() != s[right].lower():
            return False
        left += 1
        right -= 1

    return True


if __name__ == "__main__":
    assert is_palindrome("A man, a plan, a canal: Panama") == True
    assert is_palindrome("race a car")                     == False
    assert is_palindrome(" ")                              == True
    assert is_palindrome("0P")                             == False
    print("✅ All tests passed!")
