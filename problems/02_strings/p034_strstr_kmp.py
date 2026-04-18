"""
Problem 34: Implement strStr() / Needle in Haystack
Difficulty: Easy/Medium
Topic: Strings, KMP Algorithm
LeetCode: #28

Problem Statement:
    Return the index of the first occurrence of needle in haystack, or -1.

Example:
    haystack="sadbutsad", needle="sad"  → 0
    haystack="leetcode", needle="leeto" → -1

Approach 1: Python built-in (O(n*m) worst case)
Approach 2: KMP Algorithm O(n+m)
    - Build partial match (prefix) table
    - Use it to avoid redundant comparisons
"""

# Simple O(n*m)
def str_str(haystack: str, needle: str) -> int:
    return haystack.find(needle)


# KMP - O(n + m)
def str_str_kmp(haystack: str, needle: str) -> int:
    if not needle:
        return 0

    # Build KMP failure function (LPS table)
    m = len(needle)
    lps = [0] * m
    j = 0
    for i in range(1, m):
        while j and needle[i] != needle[j]:
            j = lps[j - 1]
        if needle[i] == needle[j]:
            j += 1
        lps[i] = j

    # Search
    j = 0
    for i, ch in enumerate(haystack):
        while j and ch != needle[j]:
            j = lps[j - 1]
        if ch == needle[j]:
            j += 1
        if j == m:
            return i - m + 1

    return -1


if __name__ == "__main__":
    assert str_str("sadbutsad", "sad")   == 0
    assert str_str("leetcode", "leeto")  == -1
    assert str_str_kmp("sadbutsad", "sad")  == 0
    assert str_str_kmp("leetcode", "leeto") == -1
    print("✅ All tests passed!")
