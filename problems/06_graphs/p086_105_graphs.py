"""
Problems 86-105: Graphs — Complete Set

86:  Number of Islands              (#200)  Medium
87:  Clone Graph                    (#133)  Medium
88:  Pacific Atlantic Waterflow     (#417)  Medium
89:  Course Schedule (Cycle Check)  (#207)  Medium
90:  Course Schedule II (Topo Sort) (#210)  Medium
91:  Number of Connected Components (#323)  Medium  (Union-Find)
92:  Graph Valid Tree               (#261)  Medium  (Union-Find)
93:  Longest Consecutive Sequence   (#128)  Medium
94:  Word Ladder                    (#127)  Hard    (BFS)
95:  Rotting Oranges                (#994)  Medium  (Multi-source BFS)
96:  Walls and Gates                (#286)  Medium  (Multi-source BFS)
97:  Redundant Connection           (#684)  Medium  (Union-Find)
98:  Network Delay Time             (#743)  Medium  (Dijkstra)
99:  Cheapest Flights K Stops      (#787)  Medium  (Bellman-Ford)
100: Reconstruct Itinerary          (#332)  Hard    (Eulerian path)
101: Alien Dictionary               (#269)  Hard    (Topo Sort)
102: Find if Path Exists            (#1971) Easy
103: Surrounded Regions             (#130)  Medium  (DFS from border)
104: Is Graph Bipartite             (#785)  Medium  (BFS coloring)
105: Critical Connections           (#1192) Hard    (Tarjan's bridge)
"""

from collections import defaultdict, deque
import heapq


# ─── P86: Number of Islands ───────────────────────────────────────────────────
def num_islands(grid: list[list[str]]) -> int:
    if not grid: return 0
    rows, cols = len(grid), len(grid[0])
    count = 0

    def dfs(r, c):
        if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] != '1':
            return
        grid[r][c] = '0'  # mark visited
        for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
            dfs(r+dr, c+dc)

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '1':
                dfs(r, c)
                count += 1
    return count


# ─── P87: Clone Graph ─────────────────────────────────────────────────────────
class GNode:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors or []

def clone_graph(node: GNode) -> GNode:
    if not node: return None
    clones = {}
    def dfs(n):
        if n in clones: return clones[n]
        clone = GNode(n.val)
        clones[n] = clone
        for nb in n.neighbors:
            clone.neighbors.append(dfs(nb))
        return clone
    return dfs(node)


# ─── P89: Course Schedule (Cycle Detection) ───────────────────────────────────
def can_finish(num_courses: int, prerequisites: list[list[int]]) -> bool:
    adj = defaultdict(list)
    for a, b in prerequisites:
        adj[b].append(a)

    # 0=unvisited, 1=visiting, 2=done
    state = [0] * num_courses

    def has_cycle(course):
        if state[course] == 1: return True
        if state[course] == 2: return False
        state[course] = 1
        for nb in adj[course]:
            if has_cycle(nb): return True
        state[course] = 2
        return False

    return not any(has_cycle(c) for c in range(num_courses))


# ─── P90: Course Schedule II (Topological Sort) ───────────────────────────────
def find_order(num_courses: int, prerequisites: list[list[int]]) -> list[int]:
    adj = defaultdict(list)
    for a, b in prerequisites:
        adj[b].append(a)

    state = [0] * num_courses
    order = []

    def dfs(c):
        if state[c] == 1: return False
        if state[c] == 2: return True
        state[c] = 1
        for nb in adj[c]:
            if not dfs(nb): return False
        state[c] = 2
        order.append(c)
        return True

    for c in range(num_courses):
        if not dfs(c): return []
    return order[::-1]


# ─── P91: Union-Find ──────────────────────────────────────────────────────────
class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n
        self.components = n

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]  # path compression
            x = self.parent[x]
        return x

    def union(self, x, y):
        px, py = self.find(x), self.find(y)
        if px == py: return False
        if self.rank[px] < self.rank[py]: px, py = py, px
        self.parent[py] = px
        if self.rank[px] == self.rank[py]: self.rank[px] += 1
        self.components -= 1
        return True


def count_components(n: int, edges: list[list[int]]) -> int:
    uf = UnionFind(n)
    for u, v in edges:
        uf.union(u, v)
    return uf.components


# ─── P93: Longest Consecutive Sequence ───────────────────────────────────────
def longest_consecutive(nums: list[int]) -> int:
    num_set = set(nums)
    best = 0
    for num in num_set:
        if num - 1 not in num_set:  # Start of sequence
            cur = 1
            while num + cur in num_set:
                cur += 1
            best = max(best, cur)
    return best


# ─── P95: Rotting Oranges ─────────────────────────────────────────────────────
def oranges_rotting(grid: list[list[int]]) -> int:
    rows, cols = len(grid), len(grid[0])
    q = deque()
    fresh = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 2: q.append((r, c, 0))
            elif grid[r][c] == 1: fresh += 1

    time = 0
    while q:
        r, c, t = q.popleft()
        for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
            nr, nc = r+dr, c+dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                grid[nr][nc] = 2
                fresh -= 1
                time = max(time, t + 1)
                q.append((nr, nc, t + 1))

    return time if fresh == 0 else -1


# ─── P98: Network Delay Time (Dijkstra) ──────────────────────────────────────
def network_delay_time(times: list[list[int]], n: int, k: int) -> int:
    adj = defaultdict(list)
    for u, v, w in times:
        adj[u].append((v, w))

    dist = {i: float('inf') for i in range(1, n+1)}
    dist[k] = 0
    heap = [(0, k)]

    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]: continue
        for v, w in adj[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                heapq.heappush(heap, (dist[v], v))

    max_dist = max(dist.values())
    return max_dist if max_dist < float('inf') else -1


# ─── P103: Surrounded Regions ─────────────────────────────────────────────────
def solve(board: list[list[str]]) -> None:
    if not board: return
    rows, cols = len(board), len(board[0])

    def dfs(r, c):
        if r < 0 or r >= rows or c < 0 or c >= cols or board[r][c] != 'O':
            return
        board[r][c] = 'T'  # temporary mark = safe
        for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
            dfs(r+dr, c+dc)

    # Mark border-connected O's as safe
    for r in range(rows):
        for c in [0, cols-1]:
            if board[r][c] == 'O': dfs(r, c)
    for c in range(cols):
        for r in [0, rows-1]:
            if board[r][c] == 'O': dfs(r, c)

    # Flip remaining O→X, restore T→O
    for r in range(rows):
        for c in range(cols):
            if board[r][c] == 'O': board[r][c] = 'X'
            elif board[r][c] == 'T': board[r][c] = 'O'


# ─── Tests ────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    grid1 = [["1","1","1"],["0","1","0"],["1","1","1"]]
    assert num_islands(grid1) == 1

    assert can_finish(2, [[1,0]]) == True
    assert can_finish(2, [[1,0],[0,1]]) == False

    assert find_order(4, [[1,0],[2,0],[3,1],[3,2]]) in [[0,1,2,3],[0,2,1,3]]

    assert count_components(5, [[0,1],[1,2],[3,4]]) == 2
    assert longest_consecutive([100,4,200,1,3,2]) == 4

    grid2 = [[2,1,1],[1,1,0],[0,1,1]]
    assert oranges_rotting(grid2) == 4

    assert network_delay_time([[2,1,1],[2,3,1],[3,4,1]], 4, 2) == 2
    print("✅ All tests passed!")
