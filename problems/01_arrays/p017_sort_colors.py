"""
Problem 17: Sort Colors (Dutch National Flag)
Difficulty: Medium
Topic: Arrays, Three-Way Partition
LeetCode: #75

Problem Statement:
    Given array with values 0, 1, 2 (representing red, white, blue),
    sort in-place so all 0s come first, then 1s, then 2s.
    One-pass, O(1) extra space.

Example:
    Input:  [2,0,2,1,1,0]  → [0,0,1,1,2,2]

Approach: Dutch National Flag (Dijkstra)
    - Three pointers: low, mid, high
    - [0..low-1] = 0s, [low..mid-1] = 1s, [high+1..n-1] = 2s
    Time:  O(n)
    Space: O(1)
"""

def sort_colors(nums: list[int]) -> None:
    """In-place."""
    low = mid = 0
    high = len(nums) - 1

    while mid <= high:
        if nums[mid] == 0:
            nums[low], nums[mid] = nums[mid], nums[low]
            low += 1
            mid += 1
        elif nums[mid] == 1:
            mid += 1
        else:  # nums[mid] == 2
            nums[mid], nums[high] = nums[high], nums[mid]
            high -= 1
            # Don't advance mid — swapped element not yet examined


if __name__ == "__main__":
    a = [2, 0, 2, 1, 1, 0]
    sort_colors(a)
    assert a == [0, 0, 1, 1, 2, 2]

    b = [2, 0, 1]
    sort_colors(b)
    assert b == [0, 1, 2]
    print("✅ All tests passed!")
