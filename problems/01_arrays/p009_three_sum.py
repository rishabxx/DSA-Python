"""
Problem 9: 3Sum
Difficulty: Medium
Topic: Arrays, Two Pointers
LeetCode: #15

═══════════════════════════════════════════════════════════════
PROBLEM STATEMENT
═══════════════════════════════════════════════════════════════
Given an integer array nums, return ALL unique triplets [a, b, c]
such that a + b + c = 0 and i ≠ j ≠ k (all different indices).

The solution must NOT contain duplicate triplets.

Example:
  Input:  [-1, 0, 1, 2, -1, -4]
  Output: [[-1, -1, 2], [-1, 0, 1]]

Note: [-1, 0, 1] and [-1, 0, 1] (different indices) count as ONE triplet.

═══════════════════════════════════════════════════════════════
APPROACH: Sort + Two Pointers  O(n²) time, O(1) extra space
═══════════════════════════════════════════════════════════════

Key insight: Reduce 3Sum to multiple 2Sum problems.

Fix nums[i] as the FIRST element of the triplet.
Then use TWO POINTERS to find pairs in nums[i+1..n-1] that sum to -nums[i].
  → This is exactly the 2Sum with sorted array pattern!

WHY SORT FIRST?
  1. Two pointers only work on a sorted range.
  2. Sorting lets us SKIP duplicates easily by checking nums[i] == nums[i-1].
  3. Sorting lets us EARLY TERMINATE: if nums[i] > 0, no triplet sums to 0
     (all remaining elements are ≥ nums[i] > 0, so sum > 0).

Duplicate avoidance strategy:
  - For fixed i: skip if nums[i] == nums[i-1] (already processed this value as i)
  - After finding a triplet: advance left past all duplicate nums[left] values
                              and right past all duplicate nums[right] values

═══════════════════════════════════════════════════════════════
VISUAL TRACE
═══════════════════════════════════════════════════════════════

nums = [-1, 0, 1, 2, -1, -4]
After sort: [-4, -1, -1, 0, 1, 2]
             0    1   2  3  4  5

i=0: nums[i]=-4, target=-(-4)=4
  left=1, right=5: -1+2=1 < 4 → left++
  left=2, right=5: -1+2=1 < 4 → left++
  left=3, right=5:  0+2=2 < 4 → left++
  left=4, right=5:  1+2=3 < 4 → left++
  left=5 >= right=5 → no triplets with -4

i=1: nums[i]=-1, target=1
  left=2, right=5: nums[2]+nums[5]=-1+2=1 == 1 → TRIPLET [-1,-1,2] ✓
    advance past left duplicates: nums[2]=-1, nums[3]=0 ≠ -1 → left=3
    advance past right duplicates: nums[5]=2, nums[4]=1 ≠ 2 → right=4
    both advance: left=4, right=3 → left >= right, stop

  No more: left=4 >= right=3

i=2: nums[2]==-1 == nums[1]==-1 → SKIP (avoid duplicate outer element)

i=3: nums[i]=0, target=0
  left=4, right=5: nums[4]+nums[5]=1+2=3 > 0 → right--
  left=4, right=4 → left >= right, stop

Early termination:
  i=4: nums[4]=1 > 0 → ALL remaining nums[left] and nums[right] are ≥ 1
       → sum will always be ≥ 1+1+something > 0 → BREAK early

Result: [[-1, -1, 2], [-1, 0, 1]]  ✓
"""

def three_sum(nums: list[int]) -> list[list[int]]:
    nums.sort()     # sorting enables two pointers AND easy duplicate skipping
    result = []
    n = len(nums)

    for i in range(n - 2):
        # Early termination: if smallest possible element is already > 0,
        # then any triplet will sum to > 0. No valid triplets possible.
        if nums[i] > 0:
            break

        # Skip duplicate values for the OUTER loop index.
        # If nums[i] == nums[i-1], we would generate the same triplets as before.
        if i > 0 and nums[i] == nums[i - 1]:
            continue

        # Two pointer search in nums[i+1..n-1] for pairs that sum to -nums[i]
        target = -nums[i]
        left, right = i + 1, n - 1

        while left < right:
            two_sum = nums[left] + nums[right]

            if two_sum == target:
                # Found a valid triplet!
                result.append([nums[i], nums[left], nums[right]])

                # Skip duplicates for the LEFT pointer:
                # Move left forward as long as the NEXT element is the same.
                # This ensures we don't add duplicate triplets.
                while left < right and nums[left] == nums[left + 1]:
                    left += 1

                # Skip duplicates for the RIGHT pointer:
                # Move right backward as long as the PREVIOUS element is the same.
                while left < right and nums[right] == nums[right - 1]:
                    right -= 1

                # Now advance past the matched elements themselves
                left += 1
                right -= 1

            elif two_sum < target:
                # Sum is too small → need a larger element
                # Moving left pointer right increases the sum (array is sorted)
                left += 1
            else:
                # Sum is too large → need a smaller element
                # Moving right pointer left decreases the sum
                right -= 1

    return result


# ── Tests ──────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    # Basic case with two valid triplets
    assert three_sum([-1, 0, 1, 2, -1, -4]) == [[-1, -1, 2], [-1, 0, 1]]

    # No valid triplets
    assert three_sum([0, 1, 1]) == []

    # All zeros: one triplet
    assert three_sum([0, 0, 0]) == [[0, 0, 0]]

    # Duplicates that should only produce one triplet
    assert three_sum([-2, 0, 0, 2, 2]) == [[-2, 0, 2]]

    # Single triplet
    assert three_sum([-1, 0, -1, 1, 0, 1]) == [[-1, 0, 1]]

    # Large negative elements (early termination test)
    assert three_sum([1, 2, 3]) == []   # all positive → no zero sum

    print("✅ All tests passed!")
