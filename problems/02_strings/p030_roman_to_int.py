"""
Problem 30: Roman to Integer
Difficulty: Easy
Topic: Strings, HashMap
LeetCode: #13

Problem Statement:
    Convert a Roman numeral string to an integer.
    Roman numerals: I=1, V=5, X=10, L=50, C=100, D=500, M=1000
    Subtractive cases: IV=4, IX=9, XL=40, XC=90, CD=400, CM=900

Example:
    "III"    → 3
    "LVIII"  → 58
    "MCMXCIV"→ 1994

Approach:
    - If current value < next value → subtract current
    - Else → add current
    Time:  O(n)
    Space: O(1)
"""

def roman_to_int(s: str) -> int:
    values = {'I': 1, 'V': 5, 'X': 10, 'L': 50,
              'C': 100, 'D': 500, 'M': 1000}
    total = 0
    for i in range(len(s)):
        if i + 1 < len(s) and values[s[i]] < values[s[i + 1]]:
            total -= values[s[i]]
        else:
            total += values[s[i]]
    return total


if __name__ == "__main__":
    assert roman_to_int("III")     == 3
    assert roman_to_int("LVIII")   == 58
    assert roman_to_int("MCMXCIV") == 1994
    assert roman_to_int("IV")      == 4
    assert roman_to_int("IX")      == 9
    print("✅ All tests passed!")
