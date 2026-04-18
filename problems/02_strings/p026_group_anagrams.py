"""
Problem 26: Group Anagrams
Difficulty: Medium
Topic: Strings, HashMap
LeetCode: #49

Problem Statement:
    Given an array of strings, group the anagrams together.

Example:
    Input:  ["eat","tea","tan","ate","nat","bat"]
    Output: [["bat"],["nat","tan"],["ate","eat","tea"]]

Approach: Use sorted string as key
    Time:  O(n * k log k)  where k = max word length
    Space: O(n * k)
"""

from collections import defaultdict

def group_anagrams(strs: list[str]) -> list[list[str]]:
    groups = defaultdict(list)
    for s in strs:
        key = tuple(sorted(s))   # Or ''.join(sorted(s))
        groups[key].append(s)
    return list(groups.values())


# O(n*k) version using char count as key
def group_anagrams_v2(strs: list[str]) -> list[list[str]]:
    groups = defaultdict(list)
    for s in strs:
        count = [0] * 26
        for c in s:
            count[ord(c) - ord('a')] += 1
        groups[tuple(count)].append(s)
    return list(groups.values())


if __name__ == "__main__":
    result = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    # Sort each group and sort groups for comparison
    result_sorted = sorted([sorted(g) for g in result])
    expected = sorted([sorted(g) for g in [["bat"], ["nat", "tan"], ["ate", "eat", "tea"]]])
    assert result_sorted == expected
    print("✅ All tests passed!")
