"""
Problem 7: Find Minimum in Rotated Sorted Array
Difficulty: Medium
Topic: Arrays, Binary Search
LeetCode: #153

Problem Statement:
    A sorted array has been rotated at an unknown pivot.
    Find the minimum element in O(log n) time.

Example:
    Input:  [3,4,5,1,2]  → 1
    Input:  [4,5,6,7,0,1,2]  → 0

Approach: Binary Search
    - If nums[mid] > nums[right], minimum is in right half
    - Else minimum is in left half (including mid)
    Time:  O(log n)
    Space: O(1)
"""

def find_min(nums: list[int]) -> int:
    left, right = 0, len(nums) - 1

    while left < right:
        mid = (left + right) // 2
        if nums[mid] > nums[right]:
            left = mid + 1       # min must be in the right portion
        else:
            right = mid          # mid could be the min

    return nums[left]


if __name__ == "__main__":
    assert find_min([3, 4, 5, 1, 2])        == 1
    assert find_min([4, 5, 6, 7, 0, 1, 2])  == 0
    assert find_min([11, 13, 15, 17])        == 11
    assert find_min([1])                     == 1
    print("✅ All tests passed!")
