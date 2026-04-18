"""
Problem 10: Container With Most Water
Difficulty: Medium
Topic: Arrays, Two Pointers
LeetCode: #11

Problem Statement:
    Given heights array, find two lines that together with the x-axis
    form a container that holds the most water.

Example:
    Input:  [1,8,6,2,5,4,8,3,7]
    Output: 49

Approach: Two Pointers (Greedy)
    - Start from both ends
    - Move the shorter pointer inward (can only improve by finding a taller line)
    Time:  O(n)
    Space: O(1)
"""

def max_area(height: list[int]) -> int:
    left, right = 0, len(height) - 1
    best = 0

    while left < right:
        h = min(height[left], height[right])
        w = right - left
        best = max(best, h * w)

        # Move the shorter side inward
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1

    return best


if __name__ == "__main__":
    assert max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49
    assert max_area([1, 1])                        == 1
    assert max_area([4, 3, 2, 1, 4])               == 16
    print("✅ All tests passed!")
