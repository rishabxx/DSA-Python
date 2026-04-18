"""
Problem 4: Product of Array Except Self
Difficulty: Medium
Topic: Arrays, Prefix Products
LeetCode: #238

Problem Statement:
    Given an array nums, return an array answer where answer[i] equals
    the product of all elements except nums[i].
    Must run in O(n) time WITHOUT using division.

Example:
    Input:  [1,2,3,4]
    Output: [24,12,8,6]

Approach: Prefix + Suffix Products
    - Pass 1 (left to right): prefix[i] = product of all nums[0..i-1]
    - Pass 2 (right to left): multiply prefix[i] by suffix product so far
    Time:  O(n)
    Space: O(1) output array only
"""

def product_except_self(nums: list[int]) -> list[int]:
    n = len(nums)
    result = [1] * n

    # Left pass: result[i] = product of nums[0..i-1]
    prefix = 1
    for i in range(n):
        result[i] = prefix
        prefix *= nums[i]

    # Right pass: multiply by product of nums[i+1..n-1]
    suffix = 1
    for i in range(n - 1, -1, -1):
        result[i] *= suffix
        suffix *= nums[i]

    return result


if __name__ == "__main__":
    assert product_except_self([1, 2, 3, 4]) == [24, 12, 8, 6]
    assert product_except_self([-1, 1, 0, -3, 3]) == [0, 0, 9, 0, 0]
    print("✅ All tests passed!")
