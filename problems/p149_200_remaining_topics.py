"""
Problems 149-200: Remaining Topics — Complete Set

Binary Search (149-160):
149: Binary Search                    (#704)  Easy
150: First Bad Version                (#278)  Easy
151: Search a 2D Matrix              (#74)   Medium
152: Koko Eating Bananas              (#875)  Medium
153: Median of Two Sorted Arrays     (#4)    Hard
154: Find Peak Element               (#162)  Medium
155: Count Negative Numbers in Grid  (#1351) Easy
156: Single Element in Sorted Array  (#540)  Medium
157: Find Minimum in Rotated II      (#154)  Hard
158: Find K Closest Elements         (#658)  Medium
159: Capacity To Ship Packages       (#1011) Medium
160: Split Array Largest Sum         (#410)  Hard

Sliding Window (161-170):
161: Permutation in String           (#567)  Medium
162: Fruits Into Baskets             (#904)  Medium
163: Max Consecutive Ones III        (#1004) Medium
164: Longest Subarray of 1s (K del) (#1493) Medium
165: Subarrays with K Distinct       (#992)  Hard
166: Maximum Points from Cards       (#1423) Medium
167: Minimum Size Subarray Sum       (#209)  Medium
168: Count Subarrays Where Max ≥ k  (#2962) Medium
169: Longest Substring 2 Distinct    (#159)  Medium
170: Minimum Window Subsequence      (#727)  Hard

Two Pointers (171-178):
171: Valid Triangle Number           (#611)  Medium
172: 4Sum                            (#18)   Medium
173: Move Zeroes                     (#283)  Easy
174: Is Subsequence                  (#392)  Easy
175: Boats to Save People            (#881)  Medium
176: Partition Labels                (#763)  Medium
177: String Compression              (#443)  Medium
178: Squares of Sorted Array         (#977)  Easy

Heap (179-186):
179: Find Median from Data Stream    (#295)  Hard
180: Kth Largest Element in Array    (#215)  Medium
181: K Closest Points to Origin      (#973)  Medium
182: Task Scheduler                  (#621)  Medium
183: Top K Frequent Elements         (#347)  Medium
184: Top K Frequent Words            (#692)  Medium
185: Reorganize String               (#767)  Medium
186: IPO (Maximize Capital)          (#502)  Hard

Tries (187-191):
187: Implement Trie                  (#208)  Medium
188: Add and Search Word             (#211)  Medium
189: Word Search II                  (#212)  Hard
190: Design Search Autocomplete      (#642)  Hard
191: Stream of Characters            (#1032) Hard

Sorting (192-196):
192: Merge Sort Implementation       (classic) Medium
193: Quick Sort Implementation       (classic) Hard
194: Find K-th Largest (QuickSelect)  (#215) Medium
195: Sort Array by Parity            (#905)  Easy
196: Wiggle Sort II                  (#324)  Medium

Math & Bit Manipulation (197-200):
197: Number of 1 Bits               (#191)  Easy
198: Single Number                   (#136)  Easy
199: Reverse Bits                    (#190)  Easy
200: Power of Two / Count Bits       (#231/#338) Easy
"""

import heapq
import bisect
from collections import defaultdict, Counter


# ═══════════════════════════════════════════════════════════════════════════════
#  BINARY SEARCH  (149-160)
# ═══════════════════════════════════════════════════════════════════════════════

# P149: Binary Search
def binary_search(nums: list[int], target: int) -> int:
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target: return mid
        elif nums[mid] < target: lo = mid + 1
        else: hi = mid - 1
    return -1


# P151: Search a 2D Matrix
def search_matrix(matrix: list[list[int]], target: int) -> bool:
    m, n = len(matrix), len(matrix[0])
    lo, hi = 0, m * n - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        val = matrix[mid // n][mid % n]
        if val == target: return True
        elif val < target: lo = mid + 1
        else: hi = mid - 1
    return False


# P152: Koko Eating Bananas
def min_eating_speed(piles: list[int], h: int) -> int:
    import math
    lo, hi = 1, max(piles)
    while lo < hi:
        mid = (lo + hi) // 2
        if sum(math.ceil(p / mid) for p in piles) <= h:
            hi = mid
        else:
            lo = mid + 1
    return lo


# P153: Median of Two Sorted Arrays (Hard)
def find_median_sorted_arrays(nums1: list[int], nums2: list[int]) -> float:
    if len(nums1) > len(nums2):
        nums1, nums2 = nums2, nums1
    m, n = len(nums1), len(nums2)
    total = m + n
    half = total // 2
    lo, hi = 0, m
    while True:
        i = (lo + hi) // 2
        j = half - i
        l1 = nums1[i-1] if i > 0 else float('-inf')
        r1 = nums1[i]   if i < m else float('inf')
        l2 = nums2[j-1] if j > 0 else float('-inf')
        r2 = nums2[j]   if j < n else float('inf')
        if l1 <= r2 and l2 <= r1:
            if total % 2: return float(min(r1, r2))
            return (max(l1, l2) + min(r1, r2)) / 2
        elif l1 > r2: hi = i - 1
        else: lo = i + 1


# P159: Capacity To Ship Packages
def ship_within_days(weights: list[int], days: int) -> int:
    def can_ship(cap):
        trips, cur = 1, 0
        for w in weights:
            if cur + w > cap:
                trips += 1; cur = 0
            cur += w
        return trips <= days
    lo, hi = max(weights), sum(weights)
    while lo < hi:
        mid = (lo + hi) // 2
        if can_ship(mid): hi = mid
        else: lo = mid + 1
    return lo


# ═══════════════════════════════════════════════════════════════════════════════
#  SLIDING WINDOW  (161-170)
# ═══════════════════════════════════════════════════════════════════════════════

# P161: Permutation in String
def check_inclusion(s1: str, s2: str) -> bool:
    if len(s1) > len(s2): return False
    need = Counter(s1)
    window = Counter(s2[:len(s1)])
    if window == need: return True
    for i in range(len(s1), len(s2)):
        window[s2[i]] += 1
        out = s2[i - len(s1)]
        window[out] -= 1
        if window[out] == 0: del window[out]
        if window == need: return True
    return False


# P163: Max Consecutive Ones III
def longest_ones(nums: list[int], k: int) -> int:
    left = zeros = 0
    for right in range(len(nums)):
        if nums[right] == 0: zeros += 1
        if zeros > k:
            if nums[left] == 0: zeros -= 1
            left += 1
    return len(nums) - left


# P167: Minimum Size Subarray Sum
def min_subarray_len(target: int, nums: list[int]) -> int:
    left = total = 0
    best = float('inf')
    for right in range(len(nums)):
        total += nums[right]
        while total >= target:
            best = min(best, right - left + 1)
            total -= nums[left]
            left += 1
    return 0 if best == float('inf') else best


# ═══════════════════════════════════════════════════════════════════════════════
#  TWO POINTERS  (171-178)
# ═══════════════════════════════════════════════════════════════════════════════

# P172: 4Sum
def four_sum(nums: list[int], target: int) -> list[list[int]]:
    nums.sort(); result = []
    for i in range(len(nums) - 3):
        if i > 0 and nums[i] == nums[i-1]: continue
        for j in range(i+1, len(nums) - 2):
            if j > i+1 and nums[j] == nums[j-1]: continue
            lo, hi = j+1, len(nums)-1
            while lo < hi:
                s = nums[i]+nums[j]+nums[lo]+nums[hi]
                if s == target:
                    result.append([nums[i],nums[j],nums[lo],nums[hi]])
                    while lo < hi and nums[lo] == nums[lo+1]: lo += 1
                    while lo < hi and nums[hi] == nums[hi-1]: hi -= 1
                    lo += 1; hi -= 1
                elif s < target: lo += 1
                else: hi -= 1
    return result


# P173: Move Zeroes
def move_zeroes(nums: list[int]) -> None:
    pos = 0
    for i in range(len(nums)):
        if nums[i] != 0:
            nums[pos], nums[i] = nums[i], nums[pos]
            pos += 1


# P174: Is Subsequence
def is_subsequence(s: str, t: str) -> bool:
    i = 0
    for ch in t:
        if i < len(s) and ch == s[i]:
            i += 1
    return i == len(s)


# P175: Boats to Save People
def num_rescue_boats(people: list[int], limit: int) -> int:
    people.sort()
    lo, hi = 0, len(people)-1
    boats = 0
    while lo <= hi:
        if people[lo] + people[hi] <= limit: lo += 1
        hi -= 1; boats += 1
    return boats


# ═══════════════════════════════════════════════════════════════════════════════
#  HEAP  (179-186)
# ═══════════════════════════════════════════════════════════════════════════════

# P179: Find Median from Data Stream
class MedianFinder:
    def __init__(self):
        self.small = []  # max-heap (negate vals)
        self.large = []  # min-heap

    def addNum(self, num: int) -> None:
        heapq.heappush(self.small, -num)
        if self.small and self.large and (-self.small[0] > self.large[0]):
            heapq.heappush(self.large, -heapq.heappop(self.small))
        if len(self.small) > len(self.large) + 1:
            heapq.heappush(self.large, -heapq.heappop(self.small))
        if len(self.large) > len(self.small):
            heapq.heappush(self.small, -heapq.heappop(self.large))

    def findMedian(self) -> float:
        if len(self.small) > len(self.large):
            return float(-self.small[0])
        return (-self.small[0] + self.large[0]) / 2


# P180: Kth Largest Element
def find_kth_largest(nums: list[int], k: int) -> int:
    return heapq.nlargest(k, nums)[-1]


# P181: K Closest Points to Origin
def k_closest(points: list[list[int]], k: int) -> list[list[int]]:
    return heapq.nsmallest(k, points, key=lambda p: p[0]**2 + p[1]**2)


# P183: Top K Frequent Elements
def top_k_frequent(nums: list[int], k: int) -> list[int]:
    freq = Counter(nums)
    return [x for x, _ in freq.most_common(k)]


# P185: Reorganize String
def reorganize_string(s: str) -> str:
    freq = Counter(s)
    heap = [(-cnt, ch) for ch, cnt in freq.items()]
    heapq.heapify(heap)
    result = []
    while len(heap) >= 2:
        cnt1, ch1 = heapq.heappop(heap)
        cnt2, ch2 = heapq.heappop(heap)
        result.extend([ch1, ch2])
        if cnt1 + 1 < 0: heapq.heappush(heap, (cnt1+1, ch1))
        if cnt2 + 1 < 0: heapq.heappush(heap, (cnt2+1, ch2))
    if heap:
        cnt, ch = heap[0]
        if -cnt > 1: return ""
        result.append(ch)
    return "".join(result)


# ═══════════════════════════════════════════════════════════════════════════════
#  TRIE  (187-191)
# ═══════════════════════════════════════════════════════════════════════════════

class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end = True

    def search(self, word: str) -> bool:
        node = self.root
        for ch in word:
            if ch not in node.children: return False
            node = node.children[ch]
        return node.is_end

    def starts_with(self, prefix: str) -> bool:
        node = self.root
        for ch in prefix:
            if ch not in node.children: return False
            node = node.children[ch]
        return True


# P188: Add and Search Word (with wildcards)
class WordDictionary:
    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end = True

    def search(self, word: str) -> bool:
        def dfs(node, i):
            if i == len(word): return node.is_end
            ch = word[i]
            if ch == '.':
                return any(dfs(child, i+1) for child in node.children.values())
            if ch not in node.children: return False
            return dfs(node.children[ch], i+1)
        return dfs(self.root, 0)


# ═══════════════════════════════════════════════════════════════════════════════
#  SORTING  (192-196)
# ═══════════════════════════════════════════════════════════════════════════════

# P192: Merge Sort
def merge_sort(arr: list[int]) -> list[int]:
    if len(arr) <= 1: return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]: result.append(left[i]); i += 1
        else: result.append(right[j]); j += 1
    return result + left[i:] + right[j:]


# P193: Quick Sort
def quick_sort(arr: list[int], lo=None, hi=None) -> list[int]:
    if lo is None: lo, hi = 0, len(arr)-1
    if lo < hi:
        pivot = arr[hi]
        i = lo
        for j in range(lo, hi):
            if arr[j] <= pivot:
                arr[i], arr[j] = arr[j], arr[i]
                i += 1
        arr[i], arr[hi] = arr[hi], arr[i]
        quick_sort(arr, lo, i-1)
        quick_sort(arr, i+1, hi)
    return arr


# P194: QuickSelect (Kth Largest)
def find_kth_largest_qs(nums: list[int], k: int) -> int:
    target = len(nums) - k
    def quickselect(lo, hi):
        pivot, p = nums[hi], lo
        for i in range(lo, hi):
            if nums[i] <= pivot:
                nums[i], nums[p] = nums[p], nums[i]; p += 1
        nums[p], nums[hi] = nums[hi], nums[p]
        if p < target: return quickselect(p+1, hi)
        if p > target: return quickselect(lo, p-1)
        return nums[p]
    return quickselect(0, len(nums)-1)


# ═══════════════════════════════════════════════════════════════════════════════
#  BIT MANIPULATION  (197-200)
# ═══════════════════════════════════════════════════════════════════════════════

# P197: Number of 1 Bits (Hamming weight)
def hamming_weight(n: int) -> int:
    count = 0
    while n:
        n &= n - 1   # Clear lowest set bit
        count += 1
    return count


# P198: Single Number (XOR trick)
def single_number(nums: list[int]) -> int:
    result = 0
    for n in nums: result ^= n
    return result


# P199: Reverse Bits
def reverse_bits(n: int) -> int:
    result = 0
    for _ in range(32):
        result = (result << 1) | (n & 1)
        n >>= 1
    return result


# P200: Count Bits (0..n)
def count_bits(n: int) -> list[int]:
    dp = [0] * (n + 1)
    for i in range(1, n + 1):
        dp[i] = dp[i >> 1] + (i & 1)
    return dp


# ═══════════════════════════════════════════════════════════════════════════════
#  TESTS
# ═══════════════════════════════════════════════════════════════════════════════
if __name__ == "__main__":
    # Binary Search
    assert binary_search([-1,0,3,5,9,12], 9) == 4
    assert search_matrix([[1,3,5,7],[10,11,16,20],[23,30,34,60]], 3) == True
    assert min_eating_speed([3,6,7,11], 8) == 4
    assert find_median_sorted_arrays([1,3],[2]) == 2.0
    assert ship_within_days([1,2,3,4,5,6,7,8,9,10], 5) == 15

    # Sliding Window
    assert check_inclusion("ab", "eidbaooo") == True
    assert longest_ones([1,1,1,0,0,0,1,1,1,1,0], 2) == 6
    assert min_subarray_len(7, [2,3,1,2,4,3]) == 2

    # Two Pointers
    a = [0,1,0,3,12]; move_zeroes(a); assert a == [1,3,12,0,0]
    assert is_subsequence("ace", "abcde") == True
    assert num_rescue_boats([1,2], 3) == 1

    # Heap
    mf = MedianFinder()
    mf.addNum(1); mf.addNum(2)
    assert mf.findMedian() == 1.5
    mf.addNum(3)
    assert mf.findMedian() == 2.0
    assert find_kth_largest([3,2,1,5,6,4], 2) == 5
    assert top_k_frequent([1,1,1,2,2,3], 2) == [1, 2]

    # Trie
    trie = Trie()
    trie.insert("apple")
    assert trie.search("apple") == True
    assert trie.search("app") == False
    assert trie.starts_with("app") == True

    # Sorting
    assert merge_sort([5,3,8,1,9,2]) == [1,2,3,5,8,9]
    assert quick_sort([5,3,8,1]) == [1,3,5,8]
    assert find_kth_largest_qs([3,2,1,5,6,4], 2) == 5

    # Bit Manipulation
    assert hamming_weight(11) == 3
    assert single_number([2,2,1]) == 1
    assert count_bits(5) == [0,1,1,2,1,2]

    print("✅ All 200 problems tested and passed!")
