"""
Problem 13: Find the Duplicate Number
Difficulty: Medium
Topic: Arrays, Floyd's Cycle Detection
LeetCode: #287

Problem Statement:
    Given array of n+1 integers where each is in [1, n],
    there is exactly one duplicate number. Find it.
    Must use O(1) extra space and not modify the array.

Example:
    Input:  [1,3,4,2,2]  → 2
    Input:  [3,1,3,4,2]  → 3

Approach: Floyd's Tortoise and Hare (Linked List Cycle)
    - Treat each value as a "next pointer"
    - Find cycle entry point = duplicate
    Time:  O(n)
    Space: O(1)
"""

def find_duplicate(nums: list[int]) -> int:
    # Phase 1: Find intersection point inside the cycle
    slow = fast = nums[0]
    while True:
        slow = nums[slow]
        fast = nums[nums[fast]]
        if slow == fast:
            break

    # Phase 2: Find entrance to the cycle (= duplicate)
    slow = nums[0]
    while slow != fast:
        slow = nums[slow]
        fast = nums[fast]

    return slow


if __name__ == "__main__":
    assert find_duplicate([1, 3, 4, 2, 2]) == 2
    assert find_duplicate([3, 1, 3, 4, 2]) == 3
    assert find_duplicate([1, 1])           == 1
    print("✅ All tests passed!")
