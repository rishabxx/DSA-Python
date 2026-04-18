"""
Problem 24: Longest Repeating Character Replacement
Difficulty: Medium
Topic: Strings, Sliding Window
LeetCode: #424

Problem Statement:
    You can replace at most k characters in string s.
    Find the length of the longest substring with all same characters after replacements.

Example:
    s="ABAB", k=2  → 4
    s="AABABBA", k=1  → 4

Key Insight:
    Window is valid when: (window_size - max_freq_char) <= k
    Equivalently: replacements_needed <= k
    Time:  O(n)
    Space: O(1)
"""

from collections import defaultdict

def character_replacement(s: str, k: int) -> int:
    freq = defaultdict(int)
    max_freq = best = left = 0

    for right, ch in enumerate(s):
        freq[ch] += 1
        max_freq = max(max_freq, freq[ch])

        window = right - left + 1
        if window - max_freq > k:
            freq[s[left]] -= 1
            left += 1

        best = max(best, right - left + 1)

    return best


if __name__ == "__main__":
    assert character_replacement("ABAB", 2)    == 4
    assert character_replacement("AABABBA", 1) == 4
    assert character_replacement("AAAA", 2)    == 4
    print("✅ All tests passed!")
