# ⚡ Dynamic Programming — Complete Theory Guide

---

## 1. What is Dynamic Programming?

DP solves problems by **breaking them into overlapping subproblems**, solving each
**once**, and **storing** the result. It applies when a problem has:

1. **Overlapping Subproblems** — the same subproblem is solved multiple times
2. **Optimal Substructure** — the optimal solution to a problem contains optimal
   solutions to its subproblems

```
Fibonacci WITHOUT DP (exponential!):

fib(5)
├─ fib(4)
│  ├─ fib(3)          ← computed here first time
│  │  ├─ fib(2) ←─── ← recomputed!
│  │  └─ fib(1)
│  └─ fib(2) ←─────── ← recomputed!
└─ fib(3) ←──────────── ← recomputed entirely!

Calls: fib(0)×1, fib(1)×2, fib(2)×3, fib(3)×2, fib(4)×1 → O(2ⁿ)

WITH memoization: compute each fib(i) exactly ONCE → O(n)
  fib(5) → fib(4) → fib(3) → fib(2) → fib(1) [cached] → done
```

**DP vs Greedy:**
- Greedy: make the locally optimal choice at each step (no backtracking)
- DP: explores ALL choices and picks the globally optimal one
- If greedy gives wrong answers → try DP

---

## 2. DP Framework: The 5-Step Method

```
1. DEFINE the subproblem clearly
   "dp[i] means ___"  — be very precise about what dp[i] represents.
   Bad:  dp[i] = "answer for i"
   Good: dp[i] = "maximum profit from items 0..i with unlimited capacity"

2. IDENTIFY base cases
   dp[0] = ?, dp[1] = ?  — smallest inputs with known answers.

3. FIND the recurrence relation (transition)
   dp[i] = f(dp[i-1], dp[i-2], ...)
   Think: "How does dp[i] depend on SMALLER subproblems?"

4. DETERMINE the computation ORDER
   Usually left-to-right (i increasing).
   2D: usually row by row (or by interval length for interval DP).
   Ensure: when computing dp[i], all needed dp[j] (j < i) are already computed.

5. EXTRACT the final answer
   Often dp[n], dp[-1][-1], or max/min over all dp[i].
```

**Two Styles:**
```python
# Style 1: Top-Down (Memoization) — write the recursion naturally, cache results
from functools import lru_cache

@lru_cache(maxsize=None)
def fib(n):
    if n <= 1: return n          # base cases
    return fib(n-1) + fib(n-2)  # recurrence

# Style 2: Bottom-Up (Tabulation) — fill a table iteratively
def fib_table(n):
    if n <= 1: return n
    dp = [0] * (n + 1)
    dp[1] = 1                              # base case
    for i in range(2, n + 1):
        dp[i] = dp[i-1] + dp[i-2]         # recurrence, computed in order
    return dp[n]
```

**Which style to use?**
- **Top-down** is easier to write (just add `@lru_cache`), good when not all
  subproblems are needed.
- **Bottom-up** avoids recursion stack depth issues, often faster in practice,
  and allows space optimization.

---

## 3. Pattern 1 — 1D DP

### 3.1 Climbing Stairs
```
dp[i] = number of ways to reach step i
Base:  dp[1]=1, dp[2]=2
Rule:  dp[i] = dp[i-1] + dp[i-2]
  (come from step i-1 by taking 1 step, OR from step i-2 by taking 2 steps)

i:   1   2   3   4   5
dp:  1   2   3   5   8   ← Fibonacci sequence!

Space optimization: only need last 2 values at any time:
  a, b = 1, 2
  for _ in range(3, n+1):
      a, b = b, a + b   # slide the window
  return b
```

```python
def climb_stairs(n: int) -> int:
    if n <= 2: return n
    prev2, prev1 = 1, 2        # dp[n-2], dp[n-1]
    for _ in range(3, n + 1):
        curr = prev1 + prev2   # dp[n] = dp[n-1] + dp[n-2]
        prev2, prev1 = prev1, curr
    return prev1
```

### 3.2 House Robber
```
dp[i] = maximum money robbing from houses 0..i
Recurrence: dp[i] = max(
    dp[i-1],              ← SKIP house i (take whatever was best before)
    dp[i-2] + nums[i]     ← ROB house i (can't rob i-1, use best from i-2)
)

nums: [2,  7,  9,  3,  1]

House 0: dp[0] = 2          (only choice: rob it)
House 1: max(2, 7) = 7      (skip 0 and rob 1, or rob 0 and skip 1)
House 2: max(7, 2+9) = 11   (rob 0 and 2, skip 1)
House 3: max(11, 7+3) = 11  (either way gives 11)
House 4: max(11, 11+1) = 12 ← ANSWER

Decision tree at house 2:
  Option A: skip 2 → take dp[1]=7 (best we had without house 2)
  Option B: rob 2  → take dp[0]+nums[2] = 2+9=11 ← BETTER
```

```python
def rob(nums: list[int]) -> int:
    if not nums: return 0
    if len(nums) == 1: return nums[0]
    prev2, prev1 = nums[0], max(nums[0], nums[1])
    for i in range(2, len(nums)):
        curr = max(prev1,           # skip current house
                   prev2 + nums[i]) # rob current house
        prev2, prev1 = prev1, curr
    return prev1
```

---

## 4. Pattern 2 — 2D DP (Grid)

### 4.1 Unique Paths
```
Grid m×n. Move only RIGHT (→) or DOWN (↓). How many paths from (0,0) to (m-1,n-1)?

dp[i][j] = number of distinct paths to reach cell (i,j)
Base:
  dp[0][j] = 1 for all j (top row: only reach by going right)
  dp[i][0] = 1 for all i (left column: only reach by going down)
Recurrence:
  dp[i][j] = dp[i-1][j] + dp[i][j-1]  (came from above OR from left)

3×3 grid:
  1  1  1
  1  2  3
  1  3  6     ← dp[2][2] = 6 paths  ✓
```

```python
def unique_paths(m: int, n: int) -> int:
    dp = [[1] * n for _ in range(m)]  # top row and left col initialized to 1
    for i in range(1, m):
        for j in range(1, n):
            dp[i][j] = dp[i-1][j] + dp[i][j-1]
    return dp[m-1][n-1]
```

### 4.2 Minimum Path Sum (with obstacles)
```
Grid:
  1  3  1
  1  5  1
  4  2  1

dp[i][j] = minimum cost to reach cell (i,j)
  Start: dp[0][0] = 1
  Top row: dp[0][j] = dp[0][j-1] + grid[0][j]  (only come from left)
  Left col: dp[i][0] = dp[i-1][0] + grid[i][0] (only come from above)
  Others:  dp[i][j] = grid[i][j] + min(dp[i-1][j], dp[i][j-1])

  dp:
  1  4  5
  2  7  6
  6  8  7    ← answer = dp[2][2] = 7  (path: 1→3→1→1→1)
```

---

## 5. Pattern 3 — Subsequence DP

### 5.1 Longest Common Subsequence (LCS)
```
s1 = "ABCBDAB"    s2 = "BDCAB"

dp[i][j] = length of LCS of s1[0..i-1] and s2[0..j-1]

Base: dp[0][j] = 0, dp[i][0] = 0  (LCS with empty string = 0)

Recurrence:
  if s1[i-1] == s2[j-1]:
      dp[i][j] = dp[i-1][j-1] + 1     (characters MATCH → extend LCS by 1)
  else:
      dp[i][j] = max(dp[i-1][j],       (skip char from s1)
                     dp[i][j-1])       (skip char from s2)

      ""  B  D  C  A  B
   ""[ 0  0  0  0  0  0 ]
   A [ 0  0  0  0  1  1 ]
   B [ 0  1  1  1  1  2 ]
   C [ 0  1  1  2  2  2 ]
   B [ 0  1  1  2  2  3 ]
   D [ 0  1  2  2  2  3 ]
   A [ 0  1  2  2  3  3 ]
   B [ 0  1  2  2  3  4 ]   ← LCS length = 4

LCS = "BCAB" (one valid answer)
```

```python
def longest_common_subsequence(text1: str, text2: str) -> int:
    m, n = len(text1), len(text2)
    # dp[i][j] = LCS length for text1[0..i-1] and text2[0..j-1]
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if text1[i-1] == text2[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1    # characters match
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])  # skip one
    return dp[m][n]
```

### 5.2 Edit Distance (Levenshtein)
```
word1 = "horse"   word2 = "ros"
Operations: insert, delete, replace (each costs 1)

dp[i][j] = min edit distance to convert word1[0..i-1] → word2[0..j-1]

Base:
  dp[i][0] = i  (delete all i chars)
  dp[0][j] = j  (insert all j chars)

Recurrence:
  if word1[i-1] == word2[j-1]:
      dp[i][j] = dp[i-1][j-1]          (no op needed — chars already match)
  else:
      dp[i][j] = 1 + min(
          dp[i-1][j],     # DELETE word1[i-1]
          dp[i][j-1],     # INSERT word2[j-1]
          dp[i-1][j-1]    # REPLACE word1[i-1] with word2[j-1]
      )
```

---

## 6. Pattern 4 — Knapsack DP

### 6.1 0/1 Knapsack (each item used AT MOST once)
```
Items: [(w=1,v=1), (w=2,v=6), (w=3,v=10)]  Capacity = 5

dp[i][w] = max value using FIRST i items with capacity w
Recurrence:
  if weight[i-1] > w:   can't include this item
      dp[i][w] = dp[i-1][w]
  else:                  choose max of skip or include
      dp[i][w] = max(dp[i-1][w],
                     dp[i-1][w - weight[i-1]] + value[i-1])

     w= 0  1  2  3  4  5
  [] [  0  0  0  0  0  0 ]
  i0 [  0  1  1  1  1  1 ]   item(1,1)
  i1 [  0  1  6  7  7  7 ]   item(2,6): at w=2, take item1 (v=6) > dp[i-1][2]=1
  i2 [  0  1  6 10 11 16 ]   item(3,10): at w=5, take items 1,2 (6+10) better!

Answer = dp[3][5] = 16  (items 1 and 2: w=2+3=5, v=6+10=16)
```

```python
def knapsack_01(weights, values, capacity):
    n = len(weights)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        w_i, v_i = weights[i-1], values[i-1]
        for w in range(capacity + 1):
            if w_i > w:
                dp[i][w] = dp[i-1][w]   # can't include this item
            else:
                dp[i][w] = max(dp[i-1][w],                      # skip
                               dp[i-1][w - w_i] + v_i)          # include
    return dp[n][capacity]

# Space-optimized: 1D dp array (process weights RIGHT TO LEFT to avoid reuse)
def knapsack_01_space(weights, values, capacity):
    dp = [0] * (capacity + 1)
    for w_i, v_i in zip(weights, values):
        for w in range(capacity, w_i - 1, -1):   # RIGHT TO LEFT is crucial!
            dp[w] = max(dp[w], dp[w - w_i] + v_i)
    return dp[capacity]
```

### 6.2 Coin Change (Unbounded Knapsack — items can repeat)
```
coins = [1, 2, 5]   amount = 11

dp[a] = min number of coins to make amount a
Base: dp[0] = 0  (0 coins needed for amount 0)
      dp[a] = ∞  for a > 0 initially

Recurrence: dp[a] = 1 + min(dp[a - coin] for all valid coins)

a:   0  1  2  3  4  5  6  7  8  9  10  11
dp:  0  1  1  2  2  1  2  2  3  3   2   3

For a=11:
  use coin=1: dp[10]+1 = 3
  use coin=2: dp[9]+1  = 4
  use coin=5: dp[6]+1  = 3
  min = 3  → [5, 5, 1]  ✓

KEY DIFFERENCE from 0/1 knapsack:
  In 0/1 knapsack: process inner loop RIGHT TO LEFT (prevent reuse).
  In unbounded:    process inner loop LEFT TO RIGHT (ALLOW reuse).
```

```python
def coin_change(coins: list[int], amount: int) -> int:
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0                              # base case: 0 coins for amount 0
    for a in range(1, amount + 1):
        for coin in coins:
            if coin <= a:
                dp[a] = min(dp[a], dp[a - coin] + 1)
    return dp[amount] if dp[amount] != float('inf') else -1
```

---

## 7. Pattern 5 — Interval DP

### Burst Balloons
```
balloons = [3, 1, 5, 8]  → padded: [1, 3, 1, 5, 8, 1]
                                     0  1  2  3  4  5

dp[i][j] = max coins from bursting ALL balloons in open interval (i, j)
           (i and j are boundaries that are NOT burst — they're "virtual")

Key trick: think about which balloon to burst LAST (not first).
  If k is the LAST balloon in (i,j):
    gain = balloons[i] × balloons[k] × balloons[j]
    (boundaries i and j still exist when k is burst last)
    total = dp[i][k] + gain + dp[k][j]

Fill by interval length (length 2, then 3, ...):
  length=2: dp[0][2], dp[1][3], dp[2][4], dp[3][5]
  length=3: dp[0][3], dp[1][4], dp[2][5]
  ...
  length=5: dp[0][5] = answer
```

```python
def max_coins(nums: list[int]) -> int:
    balloons = [1] + nums + [1]     # padding: boundary elements never burst
    n = len(balloons)
    dp = [[0] * n for _ in range(n)]

    # l = interval length (open interval of length l has l-1 interior points)
    for length in range(2, n):
        for left in range(0, n - length):
            right = left + length
            # Try every k as the LAST balloon to burst in (left, right)
            for k in range(left + 1, right):
                gain = balloons[left] * balloons[k] * balloons[right]
                dp[left][right] = max(dp[left][right],
                                      dp[left][k] + gain + dp[k][right])
    return dp[0][n-1]
```

---

## 8. Pattern 6 — State Machine DP (Stock Problems)

```
Buy/sell with cooldown or transaction fee:

States at each day:
  HOLDING: currently own a stock
  SOLD:    just sold (in cooldown for 1 day)
  REST:    not holding, not in cooldown

Transitions:
  HOLDING[i] = max(HOLDING[i-1],    ← keep holding
                   REST[i-1] - price[i])  ← buy today (from REST state)
  SOLD[i]    = HOLDING[i-1] + price[i]   ← sell today
  REST[i]    = max(REST[i-1],        ← stay resting
                   SOLD[i-1])        ← cooldown over

Answer = max(SOLD[n-1], REST[n-1])  (can't end in HOLDING state profitably)
```

---

## 9. DP Complexity Reference

```
┌─────────────────────────────────────┬────────────────┬──────────────┐
│ Problem Type                        │ Time           │ Space        │
├─────────────────────────────────────┼────────────────┼──────────────┤
│ 1D DP (fib, stairs, robber)         │ O(n)           │ O(1) or O(n) │
│ 2D DP (grid, LCS, edit distance)    │ O(n×m)         │ O(n×m)→O(m)  │
│ 0/1 Knapsack                        │ O(n×W)         │ O(W)         │
│ Unbounded Knapsack (coin change)    │ O(n×W)         │ O(W)         │
│ LIS (with patience sort)            │ O(n log n)     │ O(n)         │
│ Interval DP (burst balloons)        │ O(n³)          │ O(n²)        │
│ Bitmask DP (TSP, assignment)        │ O(2ⁿ × n)      │ O(2ⁿ × n)    │
└─────────────────────────────────────┴────────────────┴──────────────┘
```

---

## 10. Top-Down vs Bottom-Up Summary

```
Top-Down (Memoization):            Bottom-Up (Tabulation):
  ✓ Write naturally as recursion     ✓ No recursion stack overflow risk
  ✓ Only computes needed states      ✓ Better cache locality (sequential access)
  ✓ Easier for interval DP           ✓ Can apply space optimization
  ✗ Python recursion limit ~1000     ✗ Must fill in correct order
  ✗ Function call overhead           ✗ Sometimes need ALL states even if not needed

Choice rule:
  - n ≤ 1000: either is fine
  - n > 1000: prefer bottom-up (avoid stack overflow)
  - Interval DP: top-down is cleaner
  - When you need space optimization: bottom-up (rolling array)
```

---

## 11. Pattern Recognition Guide

| Problem says...                          | DP Pattern               | Key dp[i] definition           |
|------------------------------------------|--------------------------|--------------------------------|
| Count/max ways to do something (seq)     | 1D DP                    | dp[i] = ways/max for i         |
| Grid from top-left to bottom-right       | 2D Grid DP               | dp[i][j] = answer at cell      |
| Longest common/substring                 | 2D LCS DP                | dp[i][j] = LCS of s1[..i], s2[..j]|
| Minimum edits between strings            | 2D Edit DP               | dp[i][j] = min edits           |
| Knapsack / select items to maximize      | 0/1 Knapsack             | dp[i][w] = max val, first i    |
| Coin change / unlimited selection        | Unbounded Knapsack       | dp[amount] = min coins         |
| Burst/merge intervals for max gain       | Interval DP              | dp[l][r] = max in (l,r)        |
| Stock with states (hold/cooldown/fee)    | State Machine DP         | dp[state][i]                   |
| Partition array into equal-sum subsets   | Subset Sum (Knapsack)    | dp[s] = can reach sum s?       |
| Palindrome partitioning                  | 1D + precompute          | dp[i] = min cuts for s[0..i]   |

---

## 12. Must-Know Problems (DP)

| #   | Problem                           | Pattern                   | Difficulty |
|-----|-----------------------------------|---------------------------|-----------|
| 106 | Climbing Stairs                   | 1D Fibonacci              | Easy      |
| 107 | House Robber                      | 1D Max (skip adjacent)    | Medium    |
| 108 | House Robber II (circular)        | Run robber twice          | Medium    |
| 109 | Longest Palindromic Substring     | Expand around center / DP | Medium    |
| 112 | Coin Change                       | Unbounded Knapsack        | Medium    |
| 113 | Coin Change II (count ways)       | Unbounded Knapsack        | Medium    |
| 115 | Longest Increasing Subsequence    | 1D + Binary Search        | Medium    |
| 119 | Longest Common Subsequence        | 2D DP                     | Medium    |
| 120 | Word Break                        | 1D DP + set               | Medium    |
| 121 | Edit Distance                     | 2D DP                     | Hard      |
| 122 | Unique Paths                      | 2D Grid DP                | Medium    |
| 126 | Partition Equal Subset Sum        | 0/1 Knapsack              | Medium    |
| 127 | Target Sum (count +/- assignments)| 0/1 Knapsack variant      | Medium    |
| 128 | Interleaving String               | 2D DP                     | Hard      |
| 132 | Burst Balloons                    | Interval DP               | Hard      |
| 133 | Max Profit with Cooldown          | State Machine DP          | Medium    |
