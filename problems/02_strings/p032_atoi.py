"""
Problem 32: String to Integer (atoi)
Difficulty: Medium
Topic: Strings, Parsing
LeetCode: #8

Problem Statement:
    Implement atoi which converts a string to a 32-bit signed integer.
    Rules: skip leading whitespace, optional sign (+/-), read digits until non-digit.
    Clamp to [-2^31, 2^31 - 1].

Example:
    "42"        → 42
    "   -42"    → -42
    "4193 with words" → 4193
    "words and 987"   → 0

    Time:  O(n)
    Space: O(1)
"""

def my_atoi(s: str) -> int:
    INT_MIN, INT_MAX = -(2**31), 2**31 - 1
    i = 0
    n = len(s)

    # Skip leading whitespace
    while i < n and s[i] == ' ':
        i += 1

    if i == n:
        return 0

    # Determine sign
    sign = 1
    if s[i] in ('+', '-'):
        if s[i] == '-':
            sign = -1
        i += 1

    # Read digits
    result = 0
    while i < n and s[i].isdigit():
        digit = int(s[i])
        result = result * 10 + digit
        i += 1

    result *= sign
    return max(INT_MIN, min(INT_MAX, result))


if __name__ == "__main__":
    assert my_atoi("42")              == 42
    assert my_atoi("   -42")          == -42
    assert my_atoi("4193 with words") == 4193
    assert my_atoi("words and 987")   == 0
    assert my_atoi("-91283472332")    == -(2**31)
    print("✅ All tests passed!")
