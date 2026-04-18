"""
Problem 8: Search in Rotated Sorted Array
Difficulty: Medium
Topic: Arrays, Binary Search
LeetCode: #33

Problem Statement:
    A sorted array has been rotated. Search for target, return its index or -1.

Example:
    Input:  nums=[4,5,6,7,0,1,2], target=0  → 4

Approach: Modified Binary Search
    - Determine which half is sorted
    - Check if target lies in that sorted half
    Time:  O(log n)
    Space: O(1)
"""

def search(nums: list[int], target: int) -> int:
    left, right = 0, len(nums) - 1

    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            return mid

        # Left half is sorted
        if nums[left] <= nums[mid]:
            if nums[left] <= target < nums[mid]:
                right = mid - 1
            else:
                left = mid + 1
        # Right half is sorted
        else:
            if nums[mid] < target <= nums[right]:
                left = mid + 1
            else:
                right = mid - 1

    return -1


if __name__ == "__main__":
    assert search([4, 5, 6, 7, 0, 1, 2], 0) == 4
    assert search([4, 5, 6, 7, 0, 1, 2], 3) == -1
    assert search([1], 0)                    == -1
    assert search([1, 3], 3)                 == 1
    print("✅ All tests passed!")
