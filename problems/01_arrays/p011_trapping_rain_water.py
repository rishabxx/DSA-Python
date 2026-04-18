"""
Problem 11: Trapping Rain Water
Difficulty: Hard
Topic: Arrays, Two Pointers / Stack
LeetCode: #42

Problem Statement:
    Given n non-negative integers representing an elevation map,
    compute how much water it can trap after raining.

Example:
    Input:  [0,1,0,2,1,0,1,3,2,1,2,1]
    Output: 6

Approach: Two Pointers
    - Track max height from left and from right
    - Water at position i = min(left_max, right_max) - height[i]
    Time:  O(n)
    Space: O(1)
"""

def trap(height: list[int]) -> int:
    if not height:
        return 0

    left, right = 0, len(height) - 1
    left_max = right_max = 0
    water = 0

    while left < right:
        if height[left] <= height[right]:
            if height[left] >= left_max:
                left_max = height[left]
            else:
                water += left_max - height[left]
            left += 1
        else:
            if height[right] >= right_max:
                right_max = height[right]
            else:
                water += right_max - height[right]
            right -= 1

    return water


if __name__ == "__main__":
    assert trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]) == 6
    assert trap([4, 2, 0, 3, 2, 5])                    == 9
    assert trap([])                                      == 0
    assert trap([3, 0, 2, 0, 4])                        == 7
    print("✅ All tests passed!")
