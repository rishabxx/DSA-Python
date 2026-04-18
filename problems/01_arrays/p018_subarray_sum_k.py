"""
Problem 18: Subarray Sum Equals K
Difficulty: Medium
Topic: Arrays, Prefix Sum + HashMap
LeetCode: #560

Problem Statement:
    Count the total number of continuous subarrays whose sum equals k.

Example:
    Input:  nums=[1,1,1], k=2  → 2
    Input:  nums=[1,2,3], k=3  → 2

Key Insight:
    If prefix_sum[j] - prefix_sum[i] == k, subarray (i..j-1) sums to k.
    Rearranged: prefix_sum[i] = prefix_sum[j] - k
    Time:  O(n)
    Space: O(n)
"""

from collections import defaultdict

def subarray_sum(nums: list[int], k: int) -> int:
    count = 0
    prefix = 0
    freq = defaultdict(int)
    freq[0] = 1   # Empty prefix

    for num in nums:
        prefix += num
        count += freq[prefix - k]
        freq[prefix] += 1

    return count


if __name__ == "__main__":
    assert subarray_sum([1, 1, 1], 2)    == 2
    assert subarray_sum([1, 2, 3], 3)    == 2
    assert subarray_sum([1], 0)          == 0
    assert subarray_sum([-1, -1, 1], 0)  == 1
    print("✅ All tests passed!")
