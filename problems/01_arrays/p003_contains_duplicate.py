"""
Problem 3: Contains Duplicate
Difficulty: Easy
Topic: Arrays, Hash Set
LeetCode: #217

Problem Statement:
    Given an integer array nums, return True if any value appears at least twice.

Example:
    Input:  [1,2,3,1]  → True
    Input:  [1,2,3,4]  → False

Approach: HashSet
    Time:  O(n)
    Space: O(n)
"""

def contains_duplicate(nums: list[int]) -> bool:
    return len(nums) != len(set(nums))


# Longer but illustrative version
def contains_duplicate_v2(nums: list[int]) -> bool:
    seen = set()
    for num in nums:
        if num in seen:
            return True
        seen.add(num)
    return False


if __name__ == "__main__":
    assert contains_duplicate([1, 2, 3, 1]) == True
    assert contains_duplicate([1, 2, 3, 4]) == False
    assert contains_duplicate([1, 1, 1, 3, 3, 4, 3, 2, 4, 2]) == True
    print("✅ All tests passed!")
