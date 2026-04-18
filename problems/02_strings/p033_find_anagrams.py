"""
Problem 33: Find All Anagrams in a String
Difficulty: Medium
Topic: Strings, Sliding Window
LeetCode: #438

Problem Statement:
    Given strings s and p, return all start indices of p's anagrams in s.

Example:
    s="cbaebabacd", p="abc"  → [0, 6]
    s="abab", p="ab"         → [0, 1, 2]

Approach: Fixed-size Sliding Window with frequency comparison
    Time:  O(n)
    Space: O(1) — 26 chars
"""

from collections import Counter

def find_anagrams(s: str, p: str) -> list[int]:
    if len(p) > len(s):
        return []

    need = Counter(p)
    window = Counter(s[:len(p)])
    result = []

    if window == need:
        result.append(0)

    for i in range(len(p), len(s)):
        # Slide: add right char, remove left char
        right_ch = s[i]
        left_ch  = s[i - len(p)]

        window[right_ch] += 1
        window[left_ch]  -= 1
        if window[left_ch] == 0:
            del window[left_ch]

        if window == need:
            result.append(i - len(p) + 1)

    return result


if __name__ == "__main__":
    assert find_anagrams("cbaebabacd", "abc") == [0, 6]
    assert find_anagrams("abab", "ab")        == [0, 1, 2]
    assert find_anagrams("af", "be")          == []
    print("✅ All tests passed!")
