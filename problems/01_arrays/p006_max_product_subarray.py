"""
Problem 6: Maximum Product Subarray
Difficulty: Medium
Topic: Arrays, Dynamic Programming
LeetCode: #152

Problem Statement:
    Find the contiguous subarray that has the largest product and return it.

Example:
    Input:  [2,3,-2,4]
    Output: 6  (subarray [2,3])

Key Insight:
    Negative × Negative = Positive, so track BOTH max and min products.
    Time:  O(n)
    Space: O(1)
"""

def max_product(nums: list[int]) -> int:
    global_max = cur_max = cur_min = nums[0]

    for num in nums[1:]:
        candidates = (num, cur_max * num, cur_min * num)
        cur_max = max(candidates)
        cur_min = min(candidates)
        global_max = max(global_max, cur_max)

    return global_max


if __name__ == "__main__":
    assert max_product([2, 3, -2, 4])          == 6
    assert max_product([-2, 0, -1])            == 0
    assert max_product([-2, 3, -4])            == 24
    assert max_product([-2])                   == -2
    print("✅ All tests passed!")
