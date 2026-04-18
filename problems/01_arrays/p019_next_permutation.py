"""
Problem 19: Next Permutation
Difficulty: Medium
Topic: Arrays, In-place manipulation
LeetCode: #31

═══════════════════════════════════════════════════════════════
PROBLEM STATEMENT
═══════════════════════════════════════════════════════════════
Rearrange nums IN-PLACE into the next LEXICOGRAPHICALLY greater permutation.
If the array is the LARGEST permutation (descending order), rearrange to
the SMALLEST permutation (ascending order).

Lexicographic order = dictionary order.
  [1,2,3] → [1,3,2] → [2,1,3] → [2,3,1] → [3,1,2] → [3,2,1]
  After [3,2,1] (largest), wraps to [1,2,3] (smallest).

Example:
  [1,2,3] → [1,3,2]   (next permutation exists)
  [3,2,1] → [1,2,3]   (was already largest → wrap to smallest)
  [1,1,5] → [1,5,1]

═══════════════════════════════════════════════════════════════
ALGORITHM: 4-Step In-Place Method  O(n) time, O(1) space
═══════════════════════════════════════════════════════════════

STEP 1: Find the RIGHTMOST "ascending pair" (pivot)
  Scan from right. Find the largest index i such that nums[i] < nums[i+1].
  This is the FIRST place (from the right) where the suffix isn't fully descending.
  If NO such i exists → entire array is descending → it's the largest permutation.

STEP 2: Find the SMALLEST element to the RIGHT of i that is LARGER than nums[i]
  Call this index j. This is what we'll swap with nums[i].
  (The suffix is descending, so scan from right for first element > nums[i])

STEP 3: SWAP nums[i] and nums[j]
  This makes nums[i] slightly larger than before (next step up).

STEP 4: REVERSE the suffix (from i+1 to end)
  After the swap, the suffix is still in descending order.
  Reversing it gives the SMALLEST arrangement of the suffix elements,
  making the overall permutation the NEXT one (just barely larger).

═══════════════════════════════════════════════════════════════
VISUAL TRACE
═══════════════════════════════════════════════════════════════

Example: [1, 3, 2]  → expected: [2, 1, 3]

Array:     1    3    2
Index:     0    1    2

STEP 1: Scan right for ascending pair (nums[i] < nums[i+1]):
  i=1: nums[1]=3 >= nums[2]=2  → not ascending, keep scanning left
  i=0: nums[0]=1 <  nums[1]=3  → FOUND! pivot = i = 0

STEP 2: Find smallest element right of i=0 that's > nums[0]=1:
  Scan from right: j=2, nums[2]=2 > 1  → j=2

STEP 3: Swap nums[0] and nums[2]:
  [1, 3, 2] → [2, 3, 1]   (swapped 1 and 2)

STEP 4: Reverse suffix from index i+1=1 to end:
  Suffix = [3, 1]  → reversed = [1, 3]
  Result: [2, 1, 3]  ✓

─────────────────────────────────────────────────────────────
Example: [3, 2, 1] (largest permutation)

STEP 1: Scan right:
  i=1: 2 >= 1, skip
  i=0: 3 >= 2, skip
  i becomes -1 (loop ends without finding ascending pair)
  → NO pivot found → entire array is descending

STEP 2 & 3: Skip (no pivot)

STEP 4: Reverse ENTIRE array (from index 0):
  [3, 2, 1] → [1, 2, 3]  ✓  (smallest permutation)

─────────────────────────────────────────────────────────────
Example: [1, 1, 5]

STEP 1: i=1: nums[1]=1 < nums[2]=5 → pivot i=1
STEP 2: j=2: nums[2]=5 > nums[1]=1 → j=2
STEP 3: Swap: [1, 1, 5] → [1, 5, 1]
STEP 4: Reverse suffix from index 2 → [1] → no change
Result: [1, 5, 1]  ✓

─────────────────────────────────────────────────────────────
Example: [1, 3, 2] with duplicates in suffix: [2, 3, 1, 4, 4]

STEP 1: nums[1]=3 < nums[2]? No. nums[2]=1 < nums[3]=4. pivot i=2
STEP 2: Scan from right for first elem > nums[2]=1: j=4 (4>1)
        (We pick j=4 not j=3 because j=4 is the rightmost, giving smallest increase)
STEP 3: Swap nums[2] and nums[4]: [2,3,4,4,1]
STEP 4: Reverse suffix from i+1=3: [4,1] → [1,4]
Result: [2,3,4,1,4]  ✓

WHY does this give the NEXT permutation?
  - By moving the pivot's value up minimally (swap with just-larger j),
    we get the smallest possible increase at position i.
  - By reversing the suffix to ascending order, everything after i is
    as small as possible → together this is JUST the next permutation.
"""

def next_permutation(nums: list[int]) -> None:
    """Modifies nums IN-PLACE. Returns None."""
    n = len(nums)

    # ── STEP 1: Find pivot (rightmost ascending adjacent pair) ────────────────
    # Start from second-to-last and scan leftward.
    # We stop at the first index i where nums[i] < nums[i+1].
    i = n - 2
    while i >= 0 and nums[i] >= nums[i + 1]:
        # nums[i] >= nums[i+1] means this part of the suffix is descending.
        # A descending suffix can't produce a "next" permutation without changing
        # something to the LEFT of it. Keep scanning left.
        i -= 1

    if i >= 0:
        # Pivot found at index i. The suffix i+1..n-1 is in descending order.

        # ── STEP 2: Find the smallest element in suffix larger than nums[i] ──
        # Since suffix is descending, the RIGHTMOST element > nums[i] is the
        # smallest such element (ensures we take the tiniest step up).
        j = n - 1
        while nums[j] <= nums[i]:
            # Skip elements that are ≤ nums[i] (not valid for swap)
            j -= 1
        # Now nums[j] is the smallest value in suffix that's > nums[i]

        # ── STEP 3: Swap pivot with this element ─────────────────────────────
        nums[i], nums[j] = nums[j], nums[i]
        # After this swap, nums[i] has "stepped up" minimally.
        # The suffix (i+1..n-1) is still in descending order
        # (the swap preserved the descending property).

    # ── STEP 4: Reverse the suffix from i+1 to end ───────────────────────────
    # Reversing a descending sequence makes it ascending (= smallest order).
    # If i < 0 (no pivot found), i+1=0 so we reverse the entire array.
    nums[i + 1:] = reversed(nums[i + 1:])
    # This gives us the smallest arrangement of the remaining elements,
    # completing the "next permutation" transformation.


# ── Tests ──────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    # Standard cases
    a = [1, 2, 3]; next_permutation(a); assert a == [1, 3, 2], f"Expected [1,3,2] got {a}"
    b = [3, 2, 1]; next_permutation(b); assert b == [1, 2, 3], f"Expected [1,2,3] got {b}"
    c = [1, 1, 5]; next_permutation(c); assert c == [1, 5, 1], f"Expected [1,5,1] got {c}"
    d = [1, 3, 2]; next_permutation(d); assert d == [2, 1, 3], f"Expected [2,1,3] got {d}"

    # Single element: only one permutation → wrap to itself
    e = [1];       next_permutation(e); assert e == [1],       f"Expected [1] got {e}"

    # Two elements in ascending → swap
    f = [1, 2];    next_permutation(f); assert f == [2, 1],    f"Expected [2,1] got {f}"

    # Two elements descending → wrap
    g = [2, 1];    next_permutation(g); assert g == [1, 2],    f"Expected [1,2] got {g}"

    # Larger example
    h = [2, 3, 1, 4, 4]; next_permutation(h); assert h == [2, 3, 4, 1, 4], f"Got {h}"

    print("✅ All tests passed!")
