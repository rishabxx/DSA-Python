# 🕸️ Graphs — Complete Theory Guide

---

## 1. What is a Graph?

A graph G = (V, E) consists of a set of **vertices (nodes) V** and
a set of **edges E** connecting pairs of vertices.

```
Undirected Graph:           Directed Graph (Digraph):
   1 ─── 2                      1 ──▶ 2
   │  ╲  │                      │       ↓
   │   ╲ │                      ↓       3 ──▶ 4
   4 ─── 3                      4 ◀────────────┘

Weighted Graph:             DAG (Directed Acyclic Graph):
   A ──5── B                    A ──▶ B ──▶ D
   │       │                         │
   3       2                         ▼
   │       │                         C
   D ──1── C
```

**Graph vocabulary:**
- **Degree**: number of edges connected to a vertex
- **In-degree / Out-degree**: for directed graphs (how many edges point in/out)
- **Path**: sequence of vertices connected by edges
- **Cycle**: path that starts and ends at the same vertex
- **Connected**: there exists a path between every pair of vertices (undirected)
- **Strongly connected**: path exists from u→v AND v→u for every pair (directed)

---

## 2. Graph Representations

### 2.1 Adjacency List (MOST COMMON in interviews)
```python
# Use defaultdict(list) for convenience
from collections import defaultdict

graph = defaultdict(list)
# Add edges: 1→2, 1→4, 2→3, 3→4
graph[1] = [2, 4]
graph[2] = [1, 3]   # undirected: add both directions
graph[3] = [2, 4]
graph[4] = [1, 3]

# Weighted: store (neighbor, weight) pairs
weighted = defaultdict(list)
weighted['A'].append(('B', 5))
weighted['A'].append(('D', 3))

# Space: O(V + E)
# Access neighbors of v: O(degree(v))
# Check if edge (u,v) exists: O(degree(u))
# BEST for: sparse graphs, typical interview problems
```

### 2.2 Adjacency Matrix
```
     1  2  3  4
  1 [0, 1, 0, 1]
  2 [1, 0, 1, 0]
  3 [0, 1, 0, 1]
  4 [1, 0, 1, 0]

# Space: O(V²)   — bad for sparse graphs
# Edge check (u,v): O(1) — constant time!
# Iterate neighbors: O(V) — must scan whole row
# BEST for: dense graphs, fast edge-existence checks
```

### 2.3 Edge List
```python
edges = [(1,2), (1,4), (2,3), (3,4)]
# Or weighted: [(1,2,5), (1,4,3), ...]

# Space: O(E)
# BEST for: Union-Find problems, Kruskal's MST
```

**Grid as Graph:**
```python
# Many problems treat a 2D grid as a graph!
# Each cell (r,c) is a vertex.
# Adjacent cells (up/down/left/right) are edges.
DIRECTIONS = [(0,1), (0,-1), (1,0), (-1,0)]  # right, left, down, up

def get_neighbors(r, c, rows, cols):
    for dr, dc in DIRECTIONS:
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols:
            yield nr, nc   # in-bounds neighbor
```

---

## 3. BFS (Breadth-First Search)

*"Explore all neighbors before going deeper — use a QUEUE"*

```
Graph:  1
       / \
      2   3
     / \
    4   5

BFS from 1 (FIFO queue):
  Start: queue=[1],  visited={1}

  Dequeue 1 → process it  → enqueue unvisited neighbors 2,3
  queue=[2,3],  visited={1,2,3}

  Dequeue 2 → process it  → enqueue 4,5
  queue=[3,4,5],  visited={1,2,3,4,5}

  Dequeue 3 → no new neighbors
  Dequeue 4 → no new neighbors
  Dequeue 5 → no new neighbors

Order visited: 1, 2, 3, 4, 5  (LEVEL BY LEVEL!)
```

```python
from collections import deque

def bfs(graph, start):
    visited = {start}
    queue = deque([start])
    order = []
    while queue:
        node = queue.popleft()       # FIFO — process in arrival order
        order.append(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)    # mark BEFORE enqueuing to avoid duplicates
                queue.append(neighbor)
    return order

# BFS for shortest path (unweighted):
def bfs_shortest_path(graph, start, end):
    visited = {start}
    queue = deque([(start, [start])])  # (current node, path so far)
    while queue:
        node, path = queue.popleft()
        if node == end:
            return path         # found shortest path!
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))
    return None     # no path exists

# BFS for shortest distances:
def bfs_distances(graph, start):
    dist = {start: 0}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for neighbor in graph[node]:
            if neighbor not in dist:
                dist[neighbor] = dist[node] + 1    # 1 hop from current
                queue.append(neighbor)
    return dist
```

**Use BFS for:**
- Shortest path in UNWEIGHTED graphs (guaranteed by level-order processing)
- Level-order processing of any graph/tree
- Multi-source BFS (start from multiple sources simultaneously)
- Checking if a path exists

---

## 4. DFS (Depth-First Search)

*"Go as DEEP as possible before backtracking — use a STACK or RECURSION"*

```
Graph:  1
       / \
      2   3
     / \
    4   5

DFS from 1 (go deep, backtrack when stuck):
  Visit 1 → go to 2 (first neighbor)
  Visit 2 → go to 4 (first unvisited neighbor)
  Visit 4 → no unvisited neighbors → backtrack to 2
  Visit 5 (next unvisited neighbor of 2) → backtrack to 2 → backtrack to 1
  Visit 3 → no unvisited neighbors

Order: 1, 2, 4, 5, 3  (depends on neighbor order)
```

```python
# Recursive DFS (elegant but can hit Python's recursion limit for large graphs)
def dfs_recursive(graph, node, visited=None):
    if visited is None:
        visited = set()
    visited.add(node)
    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs_recursive(graph, neighbor, visited)
    return visited

# Iterative DFS (avoids recursion limit):
def dfs_iterative(graph, start):
    visited = set()
    stack = [start]
    order = []
    while stack:
        node = stack.pop()          # LIFO — stack behavior
        if node not in visited:
            visited.add(node)
            order.append(node)
            for neighbor in graph[node]:
                if neighbor not in visited:
                    stack.append(neighbor)
    return order
```

**Use DFS for:**
- Cycle detection
- Topological sort
- Finding connected components
- Path existence (can I reach B from A?)
- Strongly connected components (Tarjan's, Kosaraju's)

---

## 5. Core Patterns (Deep Dives)

### 5.1 Number of Islands (Grid DFS/BFS)
*"Treat grid as graph, DFS/BFS from each unvisited '1'"*

```
Grid:            Visited Status:
  1 1 0 0 0       A A 0 0 0     ← island A
  1 1 0 0 0       A A 0 0 0
  0 0 1 0 0       0 0 B 0 0     ← island B
  0 0 0 1 1       0 0 0 C C     ← island C

Answer = 3

Algorithm:
  For each cell (r,c):
    If grid[r][c] == '1' AND not visited:
      → Start DFS/BFS from here, marking all connected land as visited
      → Increment island count by 1
```

```python
def num_islands(grid: list[list[str]]) -> int:
    if not grid: return 0
    rows, cols = len(grid), len(grid[0])
    count = 0

    def dfs(r, c):
        # Base case: out of bounds or not land
        if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] != '1':
            return
        grid[r][c] = '#'    # mark as visited IN-PLACE (avoids extra visited set)
        dfs(r+1, c)         # explore down
        dfs(r-1, c)         # explore up
        dfs(r,   c+1)       # explore right
        dfs(r,   c-1)       # explore left

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '1':
                dfs(r, c)   # explore entire connected island
                count += 1  # after DFS, one full island is marked
    return count
```

### 5.2 Union-Find (Disjoint Set Union — DSU)
*"Group elements into connected components with near-O(1) union and find"*

```
Operations:
  find(x): return the REPRESENTATIVE (root) of x's component
  union(x, y): merge the components of x and y

Initially: each element is its own root
  parent = [0, 1, 2, 3, 4]   rank = [0, 0, 0, 0, 0]

union(0,1):  find(0)=0, find(1)=1 → parent[1]=0  → {0,1}, {2}, {3}, {4}
union(2,3):  find(2)=2, find(3)=3 → parent[3]=2  → {0,1}, {2,3}, {4}
union(1,3):  find(1)=0, find(3)=2 → parent[2]=0  → {0,1,2,3}, {4}

Optimization 1 — PATH COMPRESSION:
  When finding root, flatten the tree: point every node directly to root.
  find(3): 3 → 2 → 0  →  now set parent[3]=0, parent[2]=0

Optimization 2 — UNION BY RANK:
  Always attach the shorter tree under the taller tree.
  Keeps tree height O(log n).

With both optimizations: O(α(n)) ≈ O(1) per operation (inverse Ackermann)
```

```python
class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))   # initially, each node is its own root
        self.rank   = [0] * n          # rank (approximate height) of each tree
        self.components = n            # number of distinct components

    def find(self, x):
        # Path compression: make every node on the path point directly to root
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])   # recursive flatten
        return self.parent[x]

    def union(self, x, y):
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False               # already in the same component
        # Union by rank: attach smaller tree under larger tree
        if self.rank[rx] < self.rank[ry]:
            rx, ry = ry, rx            # ensure rx has higher (or equal) rank
        self.parent[ry] = rx           # attach ry's tree under rx
        if self.rank[rx] == self.rank[ry]:
            self.rank[rx] += 1         # same rank: new tree is one taller
        self.components -= 1
        return True
```

### 5.3 Topological Sort (DAG)
*"Find a linear ordering where all edges point forward"*

```
Prerequisites:
  5 → 0   (take 5 before 0)
  4 → 0   (take 4 before 0)
  5 → 2   (take 5 before 2)
  2 → 3   (take 2 before 3)
  3 → 1   (take 3 before 1)
  4 → 1   (take 4 before 1)

Valid topological order: 5 4 2 3 1 0  (many valid answers possible)

Algorithm (Kahn's — BFS-based):
  Compute in-degrees:
    0→2, 1→2, 2→1, 3→1, 4→0, 5→0

  Start with nodes having in-degree 0 (no prerequisites):
    queue = [4, 5]

  Process queue: remove node, reduce neighbors' in-degrees, add zeros:
    Pop 4 → reduce 0,1 → in-degree[0]=1, in-degree[1]=1  → output [4]
    Pop 5 → reduce 0,2 → in-degree[0]=0, in-degree[2]=0  → queue=[0,2], output [4,5]
    Pop 0 → no outgoing → output [4,5,0]
    Pop 2 → reduce 3   → in-degree[3]=0 → queue=[3]      → output [4,5,0,2]
    Pop 3 → reduce 1   → in-degree[1]=0 → queue=[1]      → output [4,5,0,2,3]
    Pop 1 → done                                           → output [4,5,0,2,3,1]

  If total output < n → CYCLE EXISTS (some nodes never reached in-degree 0)
```

```python
from collections import deque

def topological_sort(n, prerequisites):
    # Build adjacency list and in-degree array
    graph = defaultdict(list)
    in_degree = [0] * n
    for course, prereq in prerequisites:
        graph[prereq].append(course)   # prereq → course
        in_degree[course] += 1

    # Start with all nodes having no prerequisites
    queue = deque(i for i in range(n) if in_degree[i] == 0)
    order = []

    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph[node]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:   # all prerequisites now cleared
                queue.append(neighbor)

    return order if len(order) == n else []   # empty if cycle detected
```

### 5.4 Dijkstra's Algorithm (Shortest Path in Weighted Graph)
*"Greedy: always relax the cheapest unvisited node first"*

```
Graph:
    A ──1── B
    │       │
    4       2
    │       │
    D ──3── C

Dist: {A:0, B:∞, C:∞, D:∞}
Min-heap: [(0,A)]

Pop (0,A):
  Neighbor B: 0+1=1 < ∞ → dist[B]=1, push (1,B)
  Neighbor D: 0+4=4 < ∞ → dist[D]=4, push (4,D)
  heap: [(1,B),(4,D)]

Pop (1,B): [B is now finalized — shortest path to B is 1]
  Neighbor C: 1+2=3 < ∞ → dist[C]=3, push (3,C)
  heap: [(3,C),(4,D)]

Pop (3,C): [C finalized — shortest path to C is 3]
  Neighbor D: 3+3=6 > 4 → no update (D already cheaper)
  heap: [(4,D)]

Pop (4,D): [D finalized — shortest path to D is 4]

Final: A=0, B=1, C=3, D=4  ✓

WHY it's correct: once a node is popped from the min-heap, its shortest
distance is final (no future path can be shorter, since all edge weights ≥ 0).
This is WHY Dijkstra fails with negative weights (Bellman-Ford handles those).
```

```python
import heapq

def dijkstra(graph, start):
    # graph: {node: [(neighbor, weight), ...]}
    dist = {node: float('inf') for node in graph}
    dist[start] = 0
    heap = [(0, start)]   # (distance, node)

    while heap:
        d, node = heapq.heappop(heap)

        # If we already found a better path, skip this stale entry
        if d > dist[node]:
            continue

        for neighbor, weight in graph[node]:
            new_dist = dist[node] + weight
            if new_dist < dist[neighbor]:
                dist[neighbor] = new_dist
                heapq.heappush(heap, (new_dist, neighbor))

    return dist
# Time: O((V+E) log V) with adjacency list + min-heap
```

### 5.5 Multi-Source BFS (Rotting Oranges)
*"When multiple sources spread simultaneously, add ALL to queue at time=0"*

```
Grid:
  2 1 1
  1 1 0
  0 1 1

Rotten=2, Fresh=1, Empty=0.
All rotten oranges spread to adjacent fresh oranges each MINUTE.

WRONG approach: BFS from one rotten at a time (would overcount minutes).
CORRECT: put ALL rotten oranges in queue at minute 0 simultaneously.

Step 0: queue=[(0,0)]  fresh=6   minute=0
Step 1: spread from (0,0) → (0,1) and (1,0) become rotten
        queue=[(0,1),(1,0)]  fresh=4  minute=1
Step 2: spread from (0,1)→(0,2),(1,1) and (1,0)→already rotten or processed
        queue=[(0,2),(1,1)]  fresh=2  minute=2
Step 3: spread from (1,1)→(2,1)
        queue=[(2,1)]  fresh=1  minute=3
Step 4: spread from (2,1)→(2,2)
        queue=[]  fresh=0  minute=4

Answer=4. If fresh>0 at the end → some unreachable oranges → return -1.
```

```python
def oranges_rotting(grid):
    rows, cols = len(grid), len(grid[0])
    queue = deque()
    fresh = 0

    # Find all initially rotten oranges and count fresh ones
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 2:
                queue.append((r, c, 0))   # (row, col, minute)
            elif grid[r][c] == 1:
                fresh += 1

    if fresh == 0:
        return 0   # no fresh oranges → already done

    max_time = 0
    while queue:
        r, c, time = queue.popleft()
        for dr, dc in [(0,1),(0,-1),(1,0),(-1,0)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                grid[nr][nc] = 2        # mark rotten
                fresh -= 1
                max_time = max(max_time, time + 1)
                queue.append((nr, nc, time + 1))

    return max_time if fresh == 0 else -1
```

### 5.6 Cycle Detection

**Undirected Graph (DFS with parent tracking):**
```
A back-edge (to a visited non-parent node) = cycle
For DFS tree:
  WHITE = unvisited
  GRAY  = currently being processed (in DFS stack)
  BLACK = fully processed

In undirected: if we reach already-visited AND it's not our parent → cycle!
```

```python
def has_cycle_undirected(graph, n):
    visited = set()

    def dfs(node, parent):
        visited.add(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                if dfs(neighbor, node):
                    return True
            elif neighbor != parent:   # visited AND not our parent → back-edge → cycle!
                return True
        return False

    for i in range(n):
        if i not in visited:
            if dfs(i, -1):
                return True
    return False

# Directed Graph (DFS with 3-color state):
def has_cycle_directed(graph, n):
    # 0=white (unvisited), 1=gray (in stack), 2=black (done)
    color = [0] * n

    def dfs(node):
        color[node] = 1          # mark as in progress (gray)
        for neighbor in graph[node]:
            if color[neighbor] == 1:
                return True      # back-edge to a GRAY node → cycle!
            if color[neighbor] == 0:
                if dfs(neighbor):
                    return True
        color[node] = 2          # fully processed → black (no cycle here)
        return False

    for i in range(n):
        if color[i] == 0:
            if dfs(i):
                return True
    return False
```

---

## 6. Graph Algorithm Overview

```
┌──────────────────────────────╥──────────────────────────┬─────────────────┐
│ Problem                      ║ Algorithm                │ Complexity      │
╠══════════════════════════════╬══════════════════════════╪═════════════════╣
│ Connectivity (unweighted)    ║ BFS / DFS / Union-Find   │ O(V+E)          │
│ Shortest path (unweighted)   ║ BFS                      │ O(V+E)          │
│ Shortest path (weighted ≥0)  ║ Dijkstra (min-heap)      │ O((V+E) log V)  │
│ Shortest path (neg weights)  ║ Bellman-Ford             │ O(VE)           │
│ All-pairs shortest path      ║ Floyd-Warshall           │ O(V³)           │
│ Topological sort             ║ Kahn's (BFS) / DFS       │ O(V+E)          │
│ Minimum spanning tree        ║ Kruskal (DSU) / Prim     │ O(E log E)      │
│ Cycle detection (undirected) ║ DFS with parent          │ O(V+E)          │
│ Cycle detection (directed)   ║ DFS with 3-colors        │ O(V+E)          │
│ Strongly connected comps     ║ Kosaraju / Tarjan        │ O(V+E)          │
│ Bridge finding               ║ Tarjan's bridge algo     │ O(V+E)          │
│ Bipartite check              ║ BFS/DFS with 2-coloring  │ O(V+E)          │
└──────────────────────────────╨──────────────────────────┴─────────────────┘
```

---

## 7. Pattern Recognition Guide

| Problem says...                          | Think...                          |
|------------------------------------------|-----------------------------------|
| Shortest path, no weights                | BFS                               |
| Shortest path, positive weights          | Dijkstra (min-heap)               |
| Shortest path, negative weights          | Bellman-Ford                      |
| Number of connected islands/groups       | DFS/BFS on each unvisited         |
| Dependencies / prerequisites / ordering  | Topological Sort (Kahn's)         |
| All sources spread simultaneously        | Multi-source BFS                  |
| Cycle in undirected graph                | DFS with parent tracking          |
| Cycle in directed graph                  | DFS with gray/black colors        |
| Number of connected components           | Union-Find or DFS/BFS             |
| Minimum connections to merge groups      | Kruskal's (Union-Find + sort)     |
| Can I reach A from B?                    | DFS/BFS from B, check if A visited|
| Bipartite? (can 2-color?)                | BFS/DFS with color alternation    |

---

## 8. Common Mistakes

```python
# Mistake 1: Marking visited AFTER dequeuing (not before)
# If you mark AFTER dequeuing, the same node can be enqueued multiple times!
# WRONG:
  queue.append(neighbor)          # will add neighbor multiple times
  if neighbor not in visited:
      visited.add(neighbor)       # too late!
# CORRECT:
  if neighbor not in visited:
      visited.add(neighbor)       # mark BEFORE adding to queue
      queue.append(neighbor)

# Mistake 2: Modifying the grid while BFS is still reading it
# Safe: mark cell as visited immediately when added to queue

# Mistake 3: Forgetting to handle disconnected graphs
# Always loop over ALL vertices for DFS to handle multiple components:
for node in range(n):
    if node not in visited:
        dfs(node, ...)

# Mistake 4: Dijkstra with negative weights (gives wrong answer)
# Use Bellman-Ford for graphs with negative edges.

# Mistake 5: Not checking if cycle exists before topological sort
# If len(topo_order) < n → cycle exists → no valid topological order.
```

---

## 9. Must-Know Problems (Graphs)

| #   | Problem                              | Pattern                    | Difficulty |
|-----|--------------------------------------|----------------------------|-----------|
| 86  | Number of Islands                    | Grid DFS/BFS               | Medium    |
| 87  | Max Area of Island                   | Grid DFS, return area      | Medium    |
| 88  | Clone Graph                          | BFS/DFS + HashMap          | Medium    |
| 89  | Course Schedule I (can finish?)      | Topological Sort / Cycle   | Medium    |
| 90  | Course Schedule II (ordering)        | Topological Sort (Kahn's)  | Medium    |
| 91  | Number of Connected Components       | Union-Find / DFS           | Medium    |
| 92  | Redundant Connection                 | Union-Find                 | Medium    |
| 93  | Longest Consecutive Sequence         | HashSet O(n)               | Medium    |
| 94  | Word Ladder                          | BFS shortest path          | Hard      |
| 95  | Rotting Oranges                      | Multi-source BFS           | Medium    |
| 96  | Pacific Atlantic Water Flow          | Multi-source DFS/BFS       | Medium    |
| 97  | Walls and Gates                      | Multi-source BFS           | Medium    |
| 98  | Network Delay Time                   | Dijkstra                   | Medium    |
| 99  | Cheapest Flights K Stops             | Bellman-Ford / Dijkstra    | Medium    |
| 100 | Alien Dictionary                     | Topological Sort from chars| Hard      |
| 101 | Course Schedule III                  | Topological Sort           | Hard      |
| 105 | Critical Connections (Bridges)       | Tarjan's Bridge            | Hard      |
