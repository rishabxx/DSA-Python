"""
Problem 16: Missing Number
Difficulty: Easy
Topic: Arrays, Math / Bit Manipulation
LeetCode: #268

Problem Statement:
    Given range [0, n] with one missing number, find it.

Example:
    Input:  [3,0,1]  → 2

Approaches:
    A) Math: expected_sum - actual_sum
    B) XOR: XOR all indices and values (missing has no pair)
    Time:  O(n), Space: O(1) both
"""

def missing_number(nums: list[int]) -> int:
    # Approach A: Math
    n = len(nums)
    return n * (n + 1) // 2 - sum(nums)


def missing_number_xor(nums: list[int]) -> int:
    # Approach B: XOR
    result = len(nums)
    for i, num in enumerate(nums):
        result ^= i ^ num
    return result


if __name__ == "__main__":
    assert missing_number([3, 0, 1])           == 2
    assert missing_number([0, 1])              == 2
    assert missing_number([9,6,4,2,3,5,7,0,1]) == 8
    assert missing_number_xor([3, 0, 1])       == 2
    print("✅ All tests passed!")
