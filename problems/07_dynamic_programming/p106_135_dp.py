"""
Problems 106-135: Dynamic Programming — Complete Set

1-D DP:
106: Climbing Stairs                (#70)   Easy
107: House Robber                   (#198)  Medium
108: House Robber II                (#213)  Medium
109: Longest Palindromic Substring  (#5)    Medium (DP approach)
110: Palindromic Substrings         (#647)  Medium (DP approach)
111: Decode Ways                    (#91)   Medium
112: Coin Change                    (#322)  Medium
113: Maximum Product Subarray       (#152)  Medium (revisit with DP)
114: Word Break                     (#139)  Medium
115: Longest Increasing Subsequence (#300)  Medium

2-D / Grid DP:
116: Unique Paths                   (#62)   Medium
117: Unique Paths II                (#63)   Medium
118: Minimum Path Sum               (#64)   Medium
119: Longest Common Subsequence     (#1143) Medium
120: Best Time to Buy Sell + Fee    (#714)  Medium
121: Edit Distance                  (#72)   Hard
122: Interleaving String            (#97)   Medium
123: Distinct Subsequences          (#115)  Hard
124: Maximal Square                 (#221)  Medium
125: Triangle                       (#120)  Medium

Knapsack / Partition:
126: Partition Equal Subset Sum     (#416)  Medium
127: Target Sum                     (#494)  Medium
128: Last Stone Weight II           (#1049) Medium
129: Coin Change II (Combinations)  (#518)  Medium
130: Perfect Squares (BFS/DP)       (#279)  Medium

Advanced DP:
131: Jump Game II (min jumps)       (#45)   Medium
132: Burst Balloons                 (#312)  Hard
133: Regular Expression Matching    (#10)   Hard
134: Wildcard Matching              (#44)   Hard
135: Longest Valid Parentheses      (#32)   Hard
"""


# ─── P106: Climbing Stairs ────────────────────────────────────────────────────
def climb_stairs(n: int) -> int:
    """dp[i] = dp[i-1] + dp[i-2]  (Fibonacci)"""
    if n <= 2: return n
    a, b = 1, 2
    for _ in range(n - 2):
        a, b = b, a + b
    return b


# ─── P107: House Robber ───────────────────────────────────────────────────────
def rob(nums: list[int]) -> int:
    prev2 = prev1 = 0
    for num in nums:
        prev2, prev1 = prev1, max(prev1, prev2 + num)
    return prev1


# ─── P108: House Robber II (circular) ────────────────────────────────────────
def rob_ii(nums: list[int]) -> int:
    if len(nums) == 1: return nums[0]
    def rob_range(arr):
        prev2 = prev1 = 0
        for n in arr:
            prev2, prev1 = prev1, max(prev1, prev2 + n)
        return prev1
    return max(rob_range(nums[:-1]), rob_range(nums[1:]))


# ─── P111: Decode Ways ────────────────────────────────────────────────────────
def num_decodings(s: str) -> int:
    if not s or s[0] == '0': return 0
    n = len(s)
    dp = [0] * (n + 1)
    dp[0] = 1
    dp[1] = 0 if s[0] == '0' else 1
    for i in range(2, n + 1):
        one = int(s[i-1])
        two = int(s[i-2:i])
        if one != 0:
            dp[i] += dp[i-1]
        if 10 <= two <= 26:
            dp[i] += dp[i-2]
    return dp[n]


# ─── P112: Coin Change ────────────────────────────────────────────────────────
def coin_change(coins: list[int], amount: int) -> int:
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    for coin in coins:
        for a in range(coin, amount + 1):
            dp[a] = min(dp[a], dp[a - coin] + 1)
    return dp[amount] if dp[amount] != float('inf') else -1


# ─── P114: Word Break ─────────────────────────────────────────────────────────
def word_break(s: str, word_dict: list[str]) -> bool:
    words = set(word_dict)
    n = len(s)
    dp = [False] * (n + 1)
    dp[0] = True
    for i in range(1, n + 1):
        for j in range(i):
            if dp[j] and s[j:i] in words:
                dp[i] = True
                break
    return dp[n]


# ─── P115: Longest Increasing Subsequence ────────────────────────────────────
def length_of_lis(nums: list[int]) -> int:
    """O(n log n) using patience sorting (binary search)."""
    import bisect
    tails = []
    for num in nums:
        pos = bisect.bisect_left(tails, num)
        if pos == len(tails):
            tails.append(num)
        else:
            tails[pos] = num
    return len(tails)


# ─── P116: Unique Paths ───────────────────────────────────────────────────────
def unique_paths(m: int, n: int) -> int:
    dp = [1] * n
    for _ in range(1, m):
        for j in range(1, n):
            dp[j] += dp[j-1]
    return dp[n-1]


# ─── P118: Minimum Path Sum ───────────────────────────────────────────────────
def min_path_sum(grid: list[list[int]]) -> int:
    m, n = len(grid), len(grid[0])
    for i in range(m):
        for j in range(n):
            if i == 0 and j == 0: continue
            elif i == 0: grid[i][j] += grid[i][j-1]
            elif j == 0: grid[i][j] += grid[i-1][j]
            else: grid[i][j] += min(grid[i-1][j], grid[i][j-1])
    return grid[m-1][n-1]


# ─── P119: Longest Common Subsequence ────────────────────────────────────────
def lcs(text1: str, text2: str) -> int:
    m, n = len(text1), len(text2)
    dp = [[0]*(n+1) for _ in range(m+1)]
    for i in range(1, m+1):
        for j in range(1, n+1):
            if text1[i-1] == text2[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    return dp[m][n]


# ─── P121: Edit Distance ──────────────────────────────────────────────────────
def edit_distance(word1: str, word2: str) -> int:
    m, n = len(word1), len(word2)
    dp = list(range(n+1))
    for i in range(1, m+1):
        prev = dp[0]
        dp[0] = i
        for j in range(1, n+1):
            temp = dp[j]
            if word1[i-1] == word2[j-1]:
                dp[j] = prev
            else:
                dp[j] = 1 + min(prev, dp[j], dp[j-1])
            prev = temp
    return dp[n]


# ─── P124: Maximal Square ─────────────────────────────────────────────────────
def maximal_square(matrix: list[list[str]]) -> int:
    if not matrix: return 0
    m, n = len(matrix), len(matrix[0])
    dp = [[0]*(n+1) for _ in range(m+1)]
    max_side = 0
    for i in range(1, m+1):
        for j in range(1, n+1):
            if matrix[i-1][j-1] == '1':
                dp[i][j] = min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1]) + 1
                max_side = max(max_side, dp[i][j])
    return max_side * max_side


# ─── P126: Partition Equal Subset Sum ─────────────────────────────────────────
def can_partition(nums: list[int]) -> bool:
    total = sum(nums)
    if total % 2: return False
    target = total // 2
    dp = {0}
    for num in nums:
        dp |= {t + num for t in dp}
        if target in dp: return True
    return False


# ─── P129: Coin Change II ─────────────────────────────────────────────────────
def change(amount: int, coins: list[int]) -> int:
    dp = [0] * (amount + 1)
    dp[0] = 1
    for coin in coins:
        for a in range(coin, amount + 1):
            dp[a] += dp[a - coin]
    return dp[amount]


# ─── P131: Jump Game II ───────────────────────────────────────────────────────
def jump(nums: list[int]) -> int:
    """Greedy BFS: greedily jump to the farthest reachable each 'level'."""
    jumps = cur_end = cur_far = 0
    for i in range(len(nums) - 1):
        cur_far = max(cur_far, i + nums[i])
        if i == cur_end:
            jumps += 1
            cur_end = cur_far
    return jumps


# ─── P132: Burst Balloons ─────────────────────────────────────────────────────
def max_coins(nums: list[int]) -> int:
    nums = [1] + nums + [1]
    n = len(nums)
    dp = [[0]*n for _ in range(n)]
    for length in range(2, n):
        for left in range(0, n - length):
            right = left + length
            for k in range(left+1, right):
                dp[left][right] = max(
                    dp[left][right],
                    nums[left]*nums[k]*nums[right] + dp[left][k] + dp[k][right]
                )
    return dp[0][n-1]


# ─── P135: Longest Valid Parentheses ─────────────────────────────────────────
def longest_valid_parentheses(s: str) -> int:
    stack = [-1]
    best = 0
    for i, ch in enumerate(s):
        if ch == '(':
            stack.append(i)
        else:
            stack.pop()
            if not stack:
                stack.append(i)
            else:
                best = max(best, i - stack[-1])
    return best


# ─── Tests ────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    assert climb_stairs(5)                        == 8
    assert rob([2,7,9,3,1])                       == 12
    assert rob_ii([2,3,2])                        == 3
    assert num_decodings("226")                   == 3
    assert coin_change([1,5,11], 11)              == 1
    assert word_break("leetcode", ["leet","code"]) == True
    assert length_of_lis([10,9,2,5,3,7,101,18])  == 4
    assert unique_paths(3, 7)                     == 28
    assert lcs("abcde", "ace")                    == 3
    assert edit_distance("horse", "ros")          == 3
    assert can_partition([1,5,11,5])              == True
    assert change(5, [1,2,5])                     == 4
    assert jump([2,3,1,1,4])                      == 2
    assert max_coins([3,1,5,8])                   == 167
    assert longest_valid_parentheses(")()())")    == 4
    print("✅ All tests passed!")
