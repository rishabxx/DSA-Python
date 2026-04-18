# 🔙 Backtracking — Complete Theory Guide

---

## 1. What is Backtracking?

Backtracking = **DFS on a decision tree + undoing choices when you reach a dead end**.

It's a systematic way to enumerate all possible candidates for a solution and
**abandon** ("backtrack") any candidate as soon as you determine it cannot lead
to a valid or optimal solution.

```
Mental model: navigating a maze. When you hit a dead end, you retrace your
steps to the last decision point and try a different path.

Decision Tree for subsets([1,2,3]):

                      []                    ← start: empty set
              /         |         \
           pick 1     pick 2     pick 3
           [1]          [2]         [3]
           /   \          |
        [1,2]  [1,3]    [2,3]
         |
       [1,2,3]

Every node = a valid subset. Backtracking explores ALL paths.
Total subsets = 2ⁿ = 8 for n=3.
```

---

## 2. The Backtracking Template

```python
def solve(problem):
    result = []

    def backtrack(current_state, choices_remaining):
        # BASE CASE: Have we built a complete solution?
        if is_complete(current_state):
            result.append(current_state[:])   # ← ALWAYS make a COPY!
            return

        for choice in choices_remaining:
            # CONSTRAINT CHECK: Is this choice valid here?
            if not is_valid(current_state, choice):
                continue                       # prune this branch

            current_state.append(choice)       # ← MAKE choice
            backtrack(current_state, new_choices_after(choice))
            current_state.pop()                # ← UNDO choice (backtrack)

    backtrack([], all_choices)
    return result

# CRITICAL: result.append(current_state[:]) — the [:] creates a COPY.
# Without it, all entries in result point to the SAME list object,
# which will be empty after backtracking unwinds.
```

**Time complexity of backtracking:**
- Worst case: O(b^d) where b = branching factor, d = depth
- With pruning: significantly reduced in practice
- Subsets: O(2^n × n) — 2^n subsets, each O(n) to copy
- Permutations: O(n! × n) — n! permutations, each O(n) to copy

---

## 3. Core Patterns (Deep Dives)

### 3.1 Subsets (Powerset)
*"At each element, choose to INCLUDE or EXCLUDE it"*

```
nums = [1, 2, 3]    — all subsets (2³ = 8 total)

For each recursive call, we decide which elements to include,
starting from `start` to avoid duplicates:
  start=0: can include 1, 2, or 3
  start=1: can include 2 or 3 (1 already decided)
  start=2: can include 3 only

Execution trace (path = current subset):
  backtrack(start=0, path=[]):
    ADD [] to result                    ← [] is a valid subset
    i=0: path=[1] → backtrack(start=1):
      ADD [1]
      i=1: path=[1,2] → backtrack(start=2):
        ADD [1,2]
        i=2: path=[1,2,3] → backtrack(start=3):
          ADD [1,2,3] ← start > last index, no more to add
        path=[1,2] → pop → path=[1]
      i=2: path=[1,3] → backtrack(start=3):
        ADD [1,3]
      path=[1] → pop → path=[]
    i=1: path=[2] → backtrack(start=2):
      ADD [2]
      i=2: path=[2,3] → ADD [2,3]
    i=2: path=[3] → ADD [3]

Result: [[], [1], [1,2], [1,2,3], [1,3], [2], [2,3], [3]]
```

```python
def subsets(nums: list[int]) -> list[list[int]]:
    result = []

    def backtrack(start: int, path: list[int]):
        result.append(path[:])   # every state is a valid subset (including [])

        for i in range(start, len(nums)):
            path.append(nums[i])          # choose nums[i]
            backtrack(i + 1, path)        # recurse: only elements AFTER i
            path.pop()                    # undo choice

    backtrack(0, [])
    return result

# Variant: Subsets II (with DUPLICATES)
def subsets_with_dup(nums: list[int]) -> list[list[int]]:
    nums.sort()    # sort first so duplicates are adjacent
    result = []

    def backtrack(start: int, path: list[int]):
        result.append(path[:])

        for i in range(start, len(nums)):
            # Skip duplicates at the SAME RECURSIVE LEVEL
            # (already explored this value at this position)
            if i > start and nums[i] == nums[i-1]:
                continue
            path.append(nums[i])
            backtrack(i + 1, path)
            path.pop()

    backtrack(0, [])
    return result
```

---

### 3.2 Permutations
*"Choose any remaining element at each position — generate all orderings"*

```
nums = [1, 2, 3]   — 3! = 6 permutations

Each permutation uses ALL elements exactly once.
At each level, we pick from UNUSED elements (not starting index).

Decision tree:
                []
          /     |     \
        [1]    [2]    [3]
       / \    /  \    / \
    [1,2][1,3][2,1][2,3][3,1][3,2]
      |    |    |    |    |    |
   [1,2,3] [1,3,2] [2,1,3] [2,3,1] [3,1,2] [3,2,1]

Trace for path=[1,...]:
  used={1}: remaining=[2,3]
    pick 2 → path=[1,2], used={1,2}: remaining=[3]
      pick 3 → path=[1,2,3], used={1,2,3}: complete → add to result
    pick 3 → path=[1,3]: remaining=[2]
      pick 2 → path=[1,3,2]: complete → add
```

```python
def permutations(nums: list[int]) -> list[list[int]]:
    result = []
    used = [False] * len(nums)   # track which elements are in current path

    def backtrack(path: list[int]):
        if len(path) == len(nums):
            result.append(path[:])
            return
        for i in range(len(nums)):
            if used[i]:
                continue             # already in current path, skip
            if i > 0 and nums[i] == nums[i-1] and not used[i-1]:
                continue             # handle duplicates: skip if same as prev AND prev not in path
            used[i] = True
            path.append(nums[i])
            backtrack(path)
            path.pop()
            used[i] = False          # undo

    backtrack([])
    return result

# Cleaner version using `remaining` list (no `used` array needed):
def permutations_v2(nums: list[int]) -> list[list[int]]:
    result = []

    def backtrack(current: list[int], remaining: list[int]):
        if not remaining:
            result.append(current[:])
            return
        for i in range(len(remaining)):
            current.append(remaining[i])
            backtrack(current, remaining[:i] + remaining[i+1:])   # all except i
            current.pop()

    backtrack([], nums)
    return result
```

---

### 3.3 Combination Sum (Reuse Allowed)
*"Pick elements that sum to target; same element can be used multiple times"*

```
candidates=[2,3,6,7], target=7

Sorted candidates allow PRUNING: if candidate > remaining → stop trying larger candidates.

backtrack(start=0, path=[], remaining=7):
  pick 2 (remain=5):
    pick 2 (remain=3):
      pick 2 (remain=1):
        pick 2: remain=-1 → PRUNE (negative)
        pick 3: remain=-2 → PRUNE → BREAK (sorted, all further are ≥3)
      pick 3 (remain=0): → FOUND [2,2,3] ✓
    pick 3 (remain=2):
      pick 3: remain=-1 → PRUNE
      (others even larger → BREAK)
    pick 6: remain=-1 → PRUNE
  pick 3 (remain=4):
    pick 3 (remain=1): ...prune all
    pick others → prune
  pick 6 (remain=1): all prune
  pick 7 (remain=0): → FOUND [7] ✓

Final: [[2,2,3], [7]]
```

```python
def combination_sum(candidates: list[int], target: int) -> list[list[int]]:
    candidates.sort()   # sort to enable pruning (break when too large)
    result = []

    def backtrack(start: int, path: list[int], remaining: int):
        if remaining == 0:
            result.append(path[:])    # found a valid combination!
            return
        for i in range(start, len(candidates)):
            c = candidates[i]
            if c > remaining:
                break                 # PRUNE: c and all after it are too large
            path.append(c)
            backtrack(i, path, remaining - c)   # i (not i+1) = can reuse same element
            path.pop()

    backtrack(0, [], target)
    return result
```

---

### 3.4 N-Queens (Constraint Backtracking)
*"Place N queens such that no two attack each other — use sets for O(1) conflict checks"*

```
Queens attack: same row, same column, same diagonal.

n=4: Find all arrangements placing one queen per row.

Row 0:   . Q . .   (place queen at column 1)
Row 1:   . . . Q   (column 3 — avoids col 1, diagonals)
Row 2:   Q . . .   (column 0 — avoids all above)
Row 3:   . . Q .   (column 2 — avoids all above)

VALID SOLUTION! ✓

Diagonal key insight:
  ↘ diagonal: all cells with the same (row - col) value
  ↙ diagonal: all cells with the same (row + col) value

So we use THREE sets:
  cols = set of occupied columns
  diag1 = set of occupied (row-col) values (↘ diagonals)
  diag2 = set of occupied (row+col) values (↙ diagonals)

Placing queen at (row, col) is SAFE if:
  col not in cols AND (row-col) not in diag1 AND (row+col) not in diag2
```

```python
def solve_n_queens(n: int) -> list[list[str]]:
    result = []
    board = [['.' for _ in range(n)] for _ in range(n)]

    # Sets for O(1) conflict detection
    cols  = set()    # occupied columns
    diag1 = set()    # occupied (row - col) values
    diag2 = set()    # occupied (row + col) values

    def backtrack(row: int):
        if row == n:
            # All queens placed → record this solution
            result.append([''.join(r) for r in board])
            return

        for col in range(n):
            # Check if placing queen at (row, col) is safe
            if col in cols or (row - col) in diag1 or (row + col) in diag2:
                continue    # conflict → skip this column

            # PLACE queen
            board[row][col] = 'Q'
            cols.add(col)
            diag1.add(row - col)
            diag2.add(row + col)

            backtrack(row + 1)   # try to place queen in next row

            # REMOVE queen (backtrack)
            board[row][col] = '.'
            cols.remove(col)
            diag1.remove(row - col)
            diag2.remove(row + col)

    backtrack(0)
    return result
```

---

### 3.5 Word Search (Grid Backtracking)
*"Mark cells as visited during DFS; restore after backtracking"*

```
Board:                    Word: "ABCCED"
A  B  C  E
S  F  C  S
A  D  E  E

Starting from (0,0)='A':
  (0,0)A → (0,1)B → (0,2)C → need 'C': try all neighbors
    (1,2)C → need 'E': try all neighbors
      (2,2)E → need 'D': try all neighbors
        (2,1)D → FOUND all chars! → return True ✓

At each step:
  1. Check: current char matches word[index]?
  2. Mark cell as '#' (visited) to prevent reuse in THIS path
  3. Recurse in 4 directions
  4. Restore cell's original char (backtrack)
```

```python
def exist(board: list[list[str]], word: str) -> bool:
    rows, cols = len(board), len(board[0])

    def dfs(r: int, c: int, idx: int) -> bool:
        if idx == len(word):
            return True    # matched all characters!
        if r < 0 or r >= rows or c < 0 or c >= cols:
            return False   # out of bounds
        if board[r][c] != word[idx]:
            return False   # character mismatch
        if board[r][c] == '#':
            return False   # already used in current path

        # Mark as visited for this path
        temp = board[r][c]
        board[r][c] = '#'

        # Explore all 4 directions
        found = (dfs(r+1, c, idx+1) or dfs(r-1, c, idx+1) or
                 dfs(r, c+1, idx+1) or dfs(r, c-1, idx+1))

        # RESTORE cell (backtrack)
        board[r][c] = temp

        return found

    for r in range(rows):
        for c in range(cols):
            if dfs(r, c, 0):   # try starting from every cell
                return True
    return False
```

---

### 3.6 Generate Parentheses
*"Build valid sequences by tracking open/close counts — no invalid states ever explored"*

```
n=3: generate all valid combinations of 3 pairs of parentheses.

Key rules at any point in the string:
  - Can ADD '(' if open_count < n
  - Can ADD ')' if close_count < open_count  (closing only when there's an open one)

WHY this works: We only ever build VALID prefixes.
A prefix is valid if: at every position, close_count ≤ open_count.
Leaves of the decision tree are: open=n, close=n → complete valid string.

Decision tree (n=2):
              ""
             /
            "("  [open=1, close=0]
           /   \
       "(("    "()"   [open=2,c=0]  [open=1,c=1]
        |       |
      "(()"   "()("
        |       |
      "(())"  "()()"   ← both valid strings

Results: ["(())", "()()"]
```

```python
def generate_parentheses(n: int) -> list[str]:
    result = []

    def backtrack(current: str, open_count: int, close_count: int):
        if len(current) == 2 * n:
            result.append(current)
            return

        # Can add open paren if we haven't used all n of them
        if open_count < n:
            backtrack(current + '(', open_count + 1, close_count)

        # Can add close paren if there's an unclosed open paren
        if close_count < open_count:
            backtrack(current + ')', open_count, close_count + 1)

    backtrack("", 0, 0)
    return result
```

---

## 4. Pruning Strategies (Making Backtracking Fast)

```
PRUNING = eliminating branches of the decision tree EARLY before exploring them.

Strategy 1 — Sort + break on excess:
  Sort candidates. If candidates[i] > remaining → break.
  All later candidates are even larger → no need to try them.

Strategy 2 — Constraint sets (N-Queens):
  Use sets for O(1) conflict detection instead of O(n) scanning.

Strategy 3 — Skip duplicates:
  Sort input. At same recursion level, if nums[i] == nums[i-1], skip.
  (Would generate duplicate subsets/combinations.)
  if i > start and nums[i] == nums[i-1]: continue

Strategy 4 — Path length bound:
  If len(path) > max_allowed: return immediately.
  If remaining steps can't possibly complete the solution: return.

Strategy 5 — Forward checking:
  Before making a choice, verify that the remaining choices can still
  lead to a valid solution. (Common in Sudoku: check if any cell has 0 options.)
```

---

## 5. Backtracking vs DP

```
┌──────────────────────────────────────┬──────────────────────────────────┐
│ BACKTRACKING                         │ DYNAMIC PROGRAMMING              │
├──────────────────────────────────────┼──────────────────────────────────┤
│ Enumerate ALL solutions              │ Find BEST/COUNT solutions        │
│ Abandon on constraint violation      │ Build from optimal subproblems   │
│ No state reuse (or minimal)          │ Reuses overlapping subproblems   │
│ Use: generate/enumerate problems     │ Use: min/max/count optimization  │
│ Time: exponential worst case         │ Time: usually polynomial         │
│ Space: O(depth) call stack           │ Space: O(subproblem count)       │
├──────────────────────────────────────┼──────────────────────────────────┤
│ "Generate all subsets"               │ "Count subsets with sum K"       │
│ "All permutations"                   │ "Number of ways to make change"  │
│ "Solve Sudoku"                       │ "Edit distance between strings"  │
└──────────────────────────────────────┴──────────────────────────────────┘

Key question: "How many solutions do you need?"
  ALL solutions / enumerate all → Backtracking
  Count or find one optimal → DP (often faster)
```

---

## 6. Common Mistakes

```python
# Mistake 1: Forgetting to copy when appending to result
result.append(path)      # WRONG: path is mutated later → result will be wrong!
result.append(path[:])   # CORRECT: append a snapshot copy

# Mistake 2: Missing backtrack (undo) step
path.append(choice)
backtrack(...)
# path.pop()  ← forgetting this means choices accumulate incorrectly!

# Mistake 3: Not restoring grid cells in word search
board[r][c] = '#'        # mark visited
dfs(...)
# board[r][c] = temp    ← forgetting this prevents other paths from using this cell!

# Mistake 4: Duplicate results from unsorted input
# For Subsets II / Combination Sum II with duplicates:
# ALWAYS sort first, then use: if i > start and nums[i] == nums[i-1]: continue

# Mistake 5: Off-by-one in combination sum (reuse allowed)
backtrack(i, ...)        # reuse allowed: pass i (not i+1)
backtrack(i + 1, ...)    # no reuse: pass i+1
```

---

## 7. Pattern Recognition Guide

| Problem says...                           | Think...                              |
|-------------------------------------------|---------------------------------------|
| Generate ALL subsets                      | Backtracking with `start` index       |
| Generate ALL permutations                 | Backtracking with `used[]` array      |
| Find ALL valid combinations summing to K  | Combination sum backtracking          |
| Solve puzzle (Sudoku, N-Queens)           | Constraint checking + backtrack       |
| Word search in grid                       | Grid DFS with visited marking/restore |
| Generate valid parentheses                | Track open/close count bounds         |
| Partition into palindromes                | Backtrack + palindrome check          |
| Letter combinations of phone number       | Backtrack on character choices        |
| Combination Sum II (no reuse, duplicates) | Sort + skip duplicates + i+1          |

---

## 8. Must-Know Problems (Backtracking)

| #   | Problem                       | Pattern                           | Difficulty |
|-----|-------------------------------|-----------------------------------|-----------|
| 136 | Subsets                       | Basic backtracking                | Medium    |
| 137 | Subsets II (duplicates)       | Sort + skip duplicates            | Medium    |
| 138 | Permutations                  | used[] array                      | Medium    |
| 139 | Permutations II (duplicates)  | Sort + used[] + duplicate skip    | Medium    |
| 140 | Combination Sum               | Reuse allowed, sort + prune       | Medium    |
| 141 | Combination Sum II            | No reuse, sort + prune + skip dup | Medium    |
| 142 | Letter Combinations Phone     | Multi-choice at each level        | Medium    |
| 143 | Word Search                   | Grid DFS + restore                | Medium    |
| 144 | N-Queens                      | Set-based constraint check        | Hard      |
| 145 | Sudoku Solver                 | Constraint propagation            | Hard      |
| 146 | Generate Parentheses          | Open/close count tracking         | Medium    |
| 147 | Palindrome Partitioning       | Backtrack + is_palindrome check   | Medium    |
