"""
Problem 15: Jump Game
Difficulty: Medium
Topic: Arrays, Greedy
LeetCode: #55

Problem Statement:
    Given an array nums where nums[i] is max jump length at position i,
    return True if you can reach the last index.

Example:
    Input:  [2,3,1,1,4]  → True
    Input:  [3,2,1,0,4]  → False

Approach: Greedy (track max reachable index)
    Time:  O(n)
    Space: O(1)
"""

def can_jump(nums: list[int]) -> bool:
    max_reach = 0
    for i, jump in enumerate(nums):
        if i > max_reach:
            return False
        max_reach = max(max_reach, i + jump)
    return True


if __name__ == "__main__":
    assert can_jump([2, 3, 1, 1, 4]) == True
    assert can_jump([3, 2, 1, 0, 4]) == False
    assert can_jump([0])             == True
    assert can_jump([2, 0, 0])       == True
    print("✅ All tests passed!")
