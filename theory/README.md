# 🧠 DSA Theory Index

> A visual, diagram-heavy theory guide covering all 15 topics required to master the 200-problem curriculum.

---

## How to Use This

1. **Before solving a topic** → Read the corresponding theory file first
2. **Stuck on a problem** → Check the Pattern Recognition Guide in that topic's file
3. **In an interview** → Use the decision frameworks to identify the right pattern instantly

---

## 📚 Theory Files

| # | Topic | File | Problems |
|---|-------|------|----------|
| 1 | 📦 Arrays | [01_arrays.md](01_arrays.md) | P001–P020 |
| 2 | 🔤 Strings | [02_strings.md](02_strings.md) | P021–P035 |
| 3 | 🔗 Linked Lists | [03_linked_lists.md](03_linked_lists.md) | P036–P050 |
| 4 | 📚 Stacks & Queues | [04_stacks_queues.md](04_stacks_queues.md) | P051–P063 |
| 5 | 🌳 Trees | [05_trees.md](05_trees.md) | P064–P085 |
| 6 | 🕸️ Graphs | [06_graphs.md](06_graphs.md) | P086–P105 |
| 7 | ⚡ Dynamic Programming | [07_dynamic_programming.md](07_dynamic_programming.md) | P106–P135 |
| 8 | 🔙 Backtracking | [08_backtracking.md](08_backtracking.md) | P136–P148 |
| 9 | 🔍 Binary Search | [09_binary_search.md](09_binary_search.md) | P149–P160 |
| 10 | 🪟 Sliding Window & Two Pointers | [10_sliding_window_two_pointers.md](10_sliding_window_two_pointers.md) | P161–P178 |
| 11 | 🏔️ Heap | [11_heap.md](11_heap.md) | P179–P186 |
| 12 | 🔡 Tries | [12_tries.md](12_tries.md) | P187–P191 |
| 13 | ↕️ Sorting + ⚙️ Bit Manipulation | [13_sorting_and_bits.md](13_sorting_and_bits.md) | P192–P200 |

---

## 🧩 Master Pattern Decision Tree

```
What kind of problem is it?

├─ LINEAR data (array/string)?
│   ├─ Fixed or variable window condition → SLIDING WINDOW
│   ├─ Two elements, sorted, pair/sum → TWO POINTERS
│   ├─ Prefix sum / subarray sum → PREFIX SUM + HASHMAP
│   ├─ Find target in sorted → BINARY SEARCH
│   └─ Max/min subarray → KADANE'S / DP
│
├─ SEQUENCE / CHAIN?
│   ├─ Nodes with pointers → LINKED LIST
│   │   ├─ cycle? → Floyd's
│   │   ├─ middle? → slow/fast
│   │   └─ k-reverse, N-from-end? → two pointer
│   └─ Order → Stack (LIFO) or Queue (FIFO)
│       ├─ Monotone increasing/decreasing? → MONOTONIC STACK
│       └─ Next greater/smaller/window max → MONOTONIC DEQUE
│
├─ TREE?
│   ├─ Level-by-level → BFS + QUEUE
│   ├─ Path, subtree, height → DFS (recursion)
│   ├─ BST sorted order → INORDER
│   └─ BST search/LCA → Use BST ordering
│
├─ GRAPH?
│   ├─ Shortest path (unweighted) → BFS
│   ├─ Shortest path (weighted) → DIJKSTRA
│   ├─ Ordering with dependencies → TOPOLOGICAL SORT
│   ├─ Connected groups → UNION-FIND or DFS/BFS
│   └─ Cycle? → DFS with color (directed) or parent (undirected)
│
├─ COUNT/MAXIMIZE/MINIMIZE (overlapping subproblems)?
│   └─ DYNAMIC PROGRAMMING
│       ├─ 1D (stairs, robber, LIS) → dp[i]
│       ├─ 2D (grid, LCS, edit) → dp[i][j]
│       ├─ Knapsack (subset, coins) → 0/1 or Unbounded
│       └─ Interval (balloons) → dp[i][j] by length
│
├─ ENUMERATE ALL (solutions, perms, subsets)?
│   └─ BACKTRACKING (DFS + undo)
│       ├─ Subsets/combinations → start index
│       ├─ Permutations → remaining list
│       └─ Constraint puzzles → constraint checks
│
├─ TOP-K / RUNNING MAX-MIN?
│   └─ HEAP (priority queue)
│       ├─ K largest → min-heap size k
│       ├─ K smallest → max-heap size k
│       └─ Running median → two heaps
│
├─ PREFIX/WORD LOOKUP?
│   └─ TRIE (prefix tree)
│
└─ BITS / MATH?
    ├─ Single unpaired element → XOR
    ├─ Count bits → n & (n-1)
    ├─ Power of 2 → n & (n-1) == 0
    └─ Subset enumeration → bitmask 0..2^n-1
```

---

## ⏱️ Complexity Quick Reference

```
O(1)      → HashMap get/set, Array index, Stack push/pop
O(log n)  → Binary Search, Heap push/pop, BST search (balanced)
O(n)      → Linear scan, BFS/DFS, Sliding Window, Two Pointers
O(n log n)→ Sorting, Heap build k operations, Merge Sort
O(n²)     → Nested loops, Bubble/Selection Sort, 2D DP (n×n)
O(2^n)    → Subsets (backtracking), Fibonacci (no memo)
O(n!)     → Permutations
```

---

## 📅 Recommended Study Order

**Week 1–2**: Arrays → Strings → Linked Lists → Stacks & Queues  
**Week 3–4**: Trees → Graphs → Binary Search  
**Week 5–6**: Dynamic Programming → Backtracking  
**Week 7–8**: Heap → Sliding Window → Tries → Sorting → Bits

**Daily routine**:
1. Read theory section (20 min)
2. Solve 2–3 problems from that topic (60 min)
3. Review yesterday's problems (15 min)
