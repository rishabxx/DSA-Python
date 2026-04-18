"""
Problems 136-148: Backtracking — Complete Set

136: Subsets                  (#78)   Medium
137: Subsets II (duplicates)  (#90)   Medium
138: Permutations             (#46)   Medium
139: Permutations II          (#47)   Medium
140: Combination Sum          (#39)   Medium
141: Combination Sum II       (#40)   Medium
142: Letter Combinations      (#17)   Medium
143: Word Search              (#79)   Medium
144: N-Queens                 (#51)   Hard
145: Palindrome Partitioning  (#131)  Medium
146: Generate Parentheses     (#22)   Medium
147: Restore IP Addresses     (#93)   Medium
148: Sudoku Solver            (#37)   Hard
"""


# ─── P136: Subsets ────────────────────────────────────────────────────────────
def subsets(nums: list[int]) -> list[list[int]]:
    result = []
    def backtrack(start, path):
        result.append(path[:])
        for i in range(start, len(nums)):
            path.append(nums[i])
            backtrack(i + 1, path)
            path.pop()
    backtrack(0, [])
    return result


# ─── P138: Permutations ───────────────────────────────────────────────────────
def permutations(nums: list[int]) -> list[list[int]]:
    result = []
    def backtrack(path, remaining):
        if not remaining:
            result.append(path[:])
            return
        for i, num in enumerate(remaining):
            path.append(num)
            backtrack(path, remaining[:i] + remaining[i+1:])
            path.pop()
    backtrack([], nums)
    return result


# ─── P140: Combination Sum ────────────────────────────────────────────────────
def combination_sum(candidates: list[int], target: int) -> list[list[int]]:
    result = []
    candidates.sort()
    def backtrack(start, path, remaining):
        if remaining == 0:
            result.append(path[:])
            return
        for i in range(start, len(candidates)):
            if candidates[i] > remaining: break
            path.append(candidates[i])
            backtrack(i, path, remaining - candidates[i])  # reuse same element
            path.pop()
    backtrack(0, [], target)
    return result


# ─── P142: Letter Combinations Phone ─────────────────────────────────────────
def letter_combinations(digits: str) -> list[str]:
    if not digits: return []
    phone = {'2':'abc','3':'def','4':'ghi','5':'jkl',
             '6':'mno','7':'pqrs','8':'tuv','9':'wxyz'}
    result = []
    def backtrack(i, path):
        if i == len(digits):
            result.append("".join(path))
            return
        for ch in phone[digits[i]]:
            path.append(ch)
            backtrack(i + 1, path)
            path.pop()
    backtrack(0, [])
    return result


# ─── P143: Word Search ────────────────────────────────────────────────────────
def exist(board: list[list[str]], word: str) -> bool:
    rows, cols = len(board), len(board[0])
    def dfs(r, c, idx):
        if idx == len(word): return True
        if r < 0 or r >= rows or c < 0 or c >= cols: return False
        if board[r][c] != word[idx]: return False
        tmp, board[r][c] = board[r][c], '#'
        found = any(dfs(r+dr, c+dc, idx+1) for dr,dc in [(-1,0),(1,0),(0,-1),(0,1)])
        board[r][c] = tmp
        return found
    for r in range(rows):
        for c in range(cols):
            if dfs(r, c, 0): return True
    return False


# ─── P144: N-Queens ───────────────────────────────────────────────────────────
def solve_n_queens(n: int) -> list[list[str]]:
    result = []
    cols = set(); diag1 = set(); diag2 = set()
    board = [['.'] * n for _ in range(n)]

    def backtrack(row):
        if row == n:
            result.append(["".join(r) for r in board])
            return
        for col in range(n):
            if col in cols or (row-col) in diag1 or (row+col) in diag2:
                continue
            cols.add(col); diag1.add(row-col); diag2.add(row+col)
            board[row][col] = 'Q'
            backtrack(row + 1)
            cols.discard(col); diag1.discard(row-col); diag2.discard(row+col)
            board[row][col] = '.'

    backtrack(0)
    return result


# ─── P146: Generate Parentheses ───────────────────────────────────────────────
def generate_parentheses(n: int) -> list[str]:
    result = []
    def backtrack(path, open_, close_):
        if len(path) == 2 * n:
            result.append("".join(path))
            return
        if open_ < n:
            path.append('('); backtrack(path, open_+1, close_); path.pop()
        if close_ < open_:
            path.append(')'); backtrack(path, open_, close_+1); path.pop()
    backtrack([], 0, 0)
    return result


# ─── Tests ────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    assert len(subsets([1,2,3]))              == 8
    perms = permutations([1,2,3])
    assert len(perms) == 6

    cs = combination_sum([2,3,6,7], 7)
    assert sorted([sorted(c) for c in cs]) == sorted([[2,2,3],[7]])

    lc = letter_combinations("23")
    assert sorted(lc) == sorted(["ad","ae","af","bd","be","bf","cd","ce","cf"])

    board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]]
    assert exist(board, "ABCCED") == True

    queens4 = solve_n_queens(4)
    assert len(queens4) == 2

    assert sorted(generate_parentheses(3)) == sorted(["((()))","(()())","(())()","()(())","()()()"])
    print("✅ All tests passed!")
