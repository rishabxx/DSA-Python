"""
Problem 12: Rotate Array
Difficulty: Medium
Topic: Arrays, In-place manipulation
LeetCode: #189

Problem Statement:
    Rotate array to the right by k steps, in-place.

Example:
    Input:  [1,2,3,4,5,6,7], k=3
    Output: [5,6,7,1,2,3,4]

Approach: Triple Reverse
    1. Reverse entire array
    2. Reverse first k elements
    3. Reverse remaining n-k elements
    Time:  O(n)
    Space: O(1)
"""

def rotate(nums: list[int], k: int) -> None:
    """Modifies nums in place."""
    n = len(nums)
    k %= n  # Handle k >= n

    def reverse(lo: int, hi: int) -> None:
        while lo < hi:
            nums[lo], nums[hi] = nums[hi], nums[lo]
            lo += 1
            hi -= 1

    reverse(0, n - 1)
    reverse(0, k - 1)
    reverse(k, n - 1)


if __name__ == "__main__":
    a = [1, 2, 3, 4, 5, 6, 7]
    rotate(a, 3)
    assert a == [5, 6, 7, 1, 2, 3, 4]

    b = [-1, -100, 3, 99]
    rotate(b, 2)
    assert b == [3, 99, -1, -100]
    print("✅ All tests passed!")
