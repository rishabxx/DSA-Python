"""
Problem 1: Two Sum
Difficulty: Easy
Topic: Arrays, Hash Map
LeetCode: #1

═══════════════════════════════════════════════════════════════
PROBLEM STATEMENT
═══════════════════════════════════════════════════════════════
Given an array of integers `nums` and an integer `target`,
return the INDICES of the two numbers that add up to target.

Constraints:
  - Exactly one solution always exists.
  - You may not use the same element twice.
  - Return in any order.

Example:
  Input:  nums = [2, 7, 11, 15], target = 9
  Output: [0, 1]   because nums[0] + nums[1] = 2 + 7 = 9

═══════════════════════════════════════════════════════════════
APPROACH COMPARISON
═══════════════════════════════════════════════════════════════

Brute Force — O(n²) time, O(1) space:
  Check every pair (i, j) where i < j.
  Two nested loops → too slow for large inputs.

  for i in range(n):
      for j in range(i+1, n):
          if nums[i] + nums[j] == target:  ← up to n² comparisons

HashMap One-Pass — O(n) time, O(n) space:
  KEY INSIGHT: nums[i] + nums[j] = target
               → nums[j] = target - nums[i]  (the "complement")

  So at each index i, we ask: "Have I already seen target - nums[i]?"
  If YES → we found our pair immediately.
  If NO  → store nums[i] in the hashmap for future lookups.

  We only need ONE pass because:
  - When we encounter nums[j], nums[i] (its complement) is already stored.
  - We process left to right, so i < j is guaranteed.

═══════════════════════════════════════════════════════════════
VISUAL TRACE
═══════════════════════════════════════════════════════════════

nums = [2, 7, 11, 15], target = 9

i=0: num=2  complement=9-2=7   seen={}       → 7 not in seen → store {2:0}
i=1: num=7  complement=9-7=2   seen={2:0}    → 2 IS in seen at index 0
     → return [seen[2], 1] = [0, 1]  ✓

Another example: nums = [3, 2, 4], target = 6
i=0: num=3  complement=3  seen={}      → 3 not in seen → {3:0}
i=1: num=2  complement=4  seen={3:0}   → 4 not in seen → {3:0, 2:1}
i=2: num=4  complement=2  seen={3:0,2:1} → 2 IS in seen at index 1
     → return [1, 2]  ✓

Edge case: nums = [3, 3], target = 6  (same number used twice)
i=0: num=3  complement=3  seen={}   → 3 not in seen → {3:0}
i=1: num=3  complement=3  seen={3:0} → 3 IS in seen at index 0
     → return [0, 1]  ✓  (different indices, OK!)
"""

def two_sum(nums: list[int], target: int) -> list[int]:
    # Maps each number we've seen to its index in nums.
    # Using a dict gives O(1) average-case lookup (vs. O(n) for a list).
    seen = {}   # { value → index }

    for i, num in enumerate(nums):
        complement = target - num   # the number we NEED to pair with num

        if complement in seen:
            # We've already seen the complement at a previous index.
            # Since we stored it first, complement's index < i (no same-element reuse).
            return [seen[complement], i]

        # Haven't found the pair yet. Store this number for future lookups.
        # If num appears again later, this overwrites with the newer index
        # (fine, since any valid pair will still be found — the problem
        # guarantees exactly one solution).
        seen[num] = i

    return []   # unreachable if input guarantees exactly one solution


# ── Brute Force (for comparison/understanding) ────────────────────────────────
def two_sum_brute(nums: list[int], target: int) -> list[int]:
    """O(n²) — try every pair. Included for conceptual comparison only."""
    n = len(nums)
    for i in range(n):
        for j in range(i + 1, n):      # j always > i to avoid using same element
            if nums[i] + nums[j] == target:
                return [i, j]
    return []


# ── Tests ──────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    # Basic case
    assert two_sum([2, 7, 11, 15], 9) == [0, 1],  "Basic case failed"

    # Complement is later in the array
    assert two_sum([3, 2, 4], 6)      == [1, 2],  "Mid-array pair failed"

    # Both elements are the same value (different indices)
    assert two_sum([3, 3], 6)         == [0, 1],  "Duplicate values failed"

    # Negative numbers
    assert two_sum([-1, -2, -3, -4, -5], -8) == [2, 4], "Negatives failed"

    # Target larger than any single element pair
    assert two_sum([1, 2, 3, 4], 7)   == [2, 3],  "End pair failed"

    # Verify brute force matches
    test_cases = [([2,7,11,15],9), ([3,2,4],6), ([3,3],6)]
    for nums, target in test_cases:
        assert two_sum(nums, target) == two_sum_brute(nums, target)

    print("✅ All tests passed!")
