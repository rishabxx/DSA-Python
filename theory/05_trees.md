# 🌳 Trees — Complete Theory Guide

---

## 1. Tree Anatomy & Terminology

A tree is a **hierarchical, acyclic, connected** data structure.
Every tree with n nodes has exactly n-1 edges.

```
                     ┌─────┐
                     │  1  │ ← Root (depth 0, no parent)
                     └──┬──┘
              ┌──────────┴──────────┐
           ┌──┴──┐               ┌──┴──┐
           │  2  │               │  3  │  ← Depth 1 (internal nodes)
           └──┬──┘               └──┬──┘
        ┌─────┴─────┐               │
     ┌──┴──┐     ┌──┴──┐         ┌──┴──┐
     │  4  │     │  5  │         │  6  │  ← Depth 2 (leaves: no children)
     └─────┘     └─────┘         └─────┘

Terms:
  Root     = topmost node (no parent)                     → node 1
  Leaf     = node with no children                        → 4, 5, 6
  Internal = node with at least one child                 → 1, 2, 3
  Height of node = longest path DOWN to any leaf           → height(2)=1, height(1)=2
  Depth of node  = distance FROM root                     → depth(4)=2
  Subtree  = a node + ALL its descendants                 → subtree(2) = {2,4,5}
  Balanced = |height(left) - height(right)| ≤ 1 at EVERY node
  Full     = every node has 0 or 2 children
  Complete = all levels filled except possibly the last (filled left to right)
  Perfect  = all leaves at same depth, all internal nodes have 2 children
```

**Python Tree Node:**
```python
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val   = val
        self.left  = left    # pointer to left child (None if no child)
        self.right = right   # pointer to right child

# Build a small tree:
#       1
#      / \
#     2   3
root = TreeNode(1)
root.left  = TreeNode(2)
root.right = TreeNode(3)
```

---

## 2. Binary Tree vs Binary Search Tree (BST)

```
Binary Tree: each node has AT MOST 2 children. NO ordering rule.
             Any value can appear anywhere.

Binary Search Tree (BST): strictly ordered
  ┌──────────────────────────────────────────────┐
  │  For EVERY node N:                           │
  │   ALL values in LEFT  subtree  <  N.val      │
  │   ALL values in RIGHT subtree  >  N.val      │
  │   (no duplicates in standard BST)            │
  └──────────────────────────────────────────────┘

         ┌─────┐
         │  4  │
         └──┬──┘
     ┌──────┴──────┐
   ┌─┴─┐         ┌─┴─┐
   │ 2 │         │ 6 │
   └─┬─┘         └─┬─┘
  ┌──┴──┐       ┌──┴──┐
  │1   3│       │5   7│
  └─────┘       └─────┘

  Is 5 in the BST? Start at 4:
    5 > 4 → go right to 6
    5 < 6 → go left to 5
    5 == 5 → FOUND! 🎉
  Only 3 comparisons instead of scanning all 7 nodes.

Key BST insight: Inorder traversal (Left→Root→Right) always gives
sorted sequence: 1 2 3 4 5 6 7 ← use this to verify BST correctness!
```

**Why balance matters:**
```
Balanced BST (height = O(log n)): search/insert/delete = O(log n)

Degenerate BST (inserted in sorted order):
  1
   \
    2
     \
      3         ← becomes a linked list!
       \
        4       height = n, search = O(n)  ← as slow as linear scan!

Solutions: AVL trees, Red-Black trees (self-balancing BSTs)
```

---

## 3. Tree Traversals (Deep Dive)

### 3.1 DFS Traversals
*"Go DEEP before going WIDE — visit subtrees fully before backtracking"*

```
Tree:
      1
     / \
    2   3
   / \
  4   5

PREORDER  (Root → Left → Right):  1 2 4 5 3
  Visit node BEFORE its children.
  Think: "I come first, then my children."
  Use: serialize/copy tree, prefix expressions

INORDER   (Left → Root → Right):  4 2 5 1 3
  Visit LEFT subtree, THEN node, THEN right subtree.
  Think: "I'm sandwiched between my children."
  Use: BST sorted output, infix expressions

POSTORDER (Left → Right → Root):  4 5 2 3 1
  Visit children BEFORE the node.
  Think: "Children first, then me."
  Use: delete tree (delete children before parent), evaluate expression trees
```

```python
# Recursive implementations — all O(n) time, O(h) space (call stack depth = height)
def preorder(root):
    if not root:
        return
    print(root.val)    # visit BEFORE recursing
    preorder(root.left)
    preorder(root.right)

def inorder(root):
    if not root:
        return
    inorder(root.left)
    print(root.val)    # visit BETWEEN children
    inorder(root.right)

def postorder(root):
    if not root:
        return
    postorder(root.left)
    postorder(root.right)
    print(root.val)    # visit AFTER children

# Iterative inorder (common interview ask — avoids recursion limit):
def inorder_iterative(root):
    result, stack = [], []
    curr = root
    while curr or stack:
        while curr:              # go as far left as possible
            stack.append(curr)
            curr = curr.left
        curr = stack.pop()       # backtrack to last unvisited node
        result.append(curr.val)  # visit it
        curr = curr.right        # then explore its right subtree
    return result
```

### 3.2 BFS / Level Order Traversal
*"Process all nodes at depth d before any node at depth d+1 — use a QUEUE"*

```
Tree:
      1
     / \
    2   3
   / \   \
  4   5   6

Queue-based BFS (imagine a conveyor belt):
  Step 0: queue=[1]
  Step 1: Pop 1 → output [1]  ; enqueue 2 and 3    → queue=[2,3]
  Step 2: Pop 2 → output [2]  ; enqueue 4 and 5    → queue=[3,4,5]
  Step 3: Pop 3 → output [3]  ; enqueue 6          → queue=[4,5,6]
  Step 4: Pop 4 → output [4]  ; no children        → queue=[5,6]
  Step 5: Pop 5 → output [5]  ; no children        → queue=[6]
  Step 6: Pop 6 → output [6]  ; no children        → queue=[]

Level order: [[1], [2,3], [4,5,6]]

KEY: To capture levels separately, note the queue size at the START of each level.
```

```python
from collections import deque

def level_order(root):
    if not root:
        return []
    result = []
    queue = deque([root])
    while queue:
        level_size = len(queue)      # FREEZE the count at start of this level
        level = []
        for _ in range(level_size):  # process exactly this level's nodes
            node = queue.popleft()
            level.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        result.append(level)
    return result
```

---

## 4. Key Algorithms (Deep Dives)

### 4.1 Max Depth (Height)
*"Height = 1 + max(height of left subtree, height of right subtree)"*

```python
def max_depth(root):
    # Base case: None node has depth 0 (contributes nothing)
    if not root:
        return 0
    # Recurse on both subtrees (postorder — children before parent)
    left_depth  = max_depth(root.left)
    right_depth = max_depth(root.right)
    # This node adds 1 to the taller subtree's depth
    return 1 + max(left_depth, right_depth)

# Trace for our example tree (1 → 2,3; 2 → 4,5):
# max_depth(4) = 1  (leaf)
# max_depth(5) = 1  (leaf)
# max_depth(2) = 1 + max(1,1) = 2
# max_depth(3) = 1 + max(0,0) = 1  (3 is a leaf here)
# max_depth(1) = 1 + max(2,1) = 3  ✓
```

### 4.2 Diameter of Binary Tree
*"The diameter passes through some node N = left_height(N) + right_height(N)"*

**Critical insight:** The longest path does NOT have to pass through the root!
It can be entirely within a subtree. So we must check every node.

```
       1
      / \
     2   3
    / \
   4   5

At node 4: diameter through 4 = 0+0 = 0  (leaf)
At node 5: diameter through 5 = 0+0 = 0  (leaf)
At node 2: diameter through 2 = height(4) + height(5) = 1+1 = 2
At node 3: diameter through 3 = 0+0 = 0  (leaf)
At node 1: diameter through 1 = height(2) + height(3) = 2+1 = 3
              (path: 4→2→1→3 OR 5→2→1→3)

Global maximum = 3  ✓

Note: The path 4→2→5 (also length 2) is fully inside subtree of 2,
and is already captured when we process node 2.
```

```python
def diameter_of_binary_tree(root):
    self_diameter = 0    # track the global max across all nodes

    def height(node):
        nonlocal self_diameter
        if not node:
            return 0
        left_h  = height(node.left)
        right_h = height(node.right)
        # At this node, the longest path THROUGH this node is:
        self_diameter = max(self_diameter, left_h + right_h)
        # Return height of this subtree to the parent
        return 1 + max(left_h, right_h)

    height(root)
    return self_diameter
```

### 4.3 Validate BST
*"Pass down the valid range [min_val, max_val] at each node"*

**Common mistake:** checking only `node.val > node.left.val` (immediate children only).
This misses the case where a value in the left subtree is greater than an ancestor.

```
WRONG approach:        CORRECT approach:
      5                      5
     / \                    / \
    1   4   ← Is 4<5? Yes  1   4   ← 4 must be > 5 but 4 < 5 → INVALID BST
       / \                     / \
      3   6                   3   6
         (4 seems valid locally but 4 is in right subtree of 5, must be > 5!)

Correct: pass bounds down:
  validate(5, -∞, +∞):   5 ∈ (-∞,+∞) ✓
    validate(1, -∞, 5):  1 ∈ (-∞,5)  ✓  (legal range for left child of 5)
    validate(4, 5, +∞):  4 ∉ (5,+∞)  ✗ → NOT a valid BST!
```

```python
def is_valid_bst(root):
    def validate(node, min_val, max_val):
        if not node:
            return True            # empty subtree is always valid
        # Node value must be STRICTLY within the bounds inherited from ancestors
        if not (min_val < node.val < max_val):
            return False
        # Left child: must be < node.val (upper bound tightens)
        # Right child: must be > node.val (lower bound tightens)
        return (validate(node.left,  min_val, node.val) and
                validate(node.right, node.val, max_val))

    return validate(root, float('-inf'), float('inf'))
```

### 4.4 Lowest Common Ancestor (LCA)

**In a BST** (use ordering property — no need to explore both subtrees):
```
BST:    6
       / \
      2   8
     / \
    0   4
       / \
      3   5

LCA(3, 5): both < 6 → go left to 2
           both > 2 → go right to 4
           3 < 4 < 5 → node 4 splits them → LCA = 4  ✓

LCA(2, 8): 2 < 6 < 8 → node 6 splits them → LCA = 6  ✓
```

```python
def lca_bst(root, p, q):
    while root:
        if p.val < root.val and q.val < root.val:
            root = root.left     # both in left subtree
        elif p.val > root.val and q.val > root.val:
            root = root.right    # both in right subtree
        else:
            return root          # they split here → this IS the LCA

# In a GENERAL binary tree (not BST) — post-order DFS approach:
def lca_binary_tree(root, p, q):
    if not root or root == p or root == q:
        # If root is None → no LCA here
        # If root IS p or q → this IS the LCA (the other must be in its subtree)
        return root
    left  = lca_binary_tree(root.left,  p, q)   # search left subtree
    right = lca_binary_tree(root.right, p, q)   # search right subtree
    if left and right:
        return root   # p found in one subtree, q in the other → root is LCA
    return left or right   # both found in same subtree, return that result
```

### 4.5 Serialize / Deserialize a Binary Tree
*"Use preorder traversal with null markers to uniquely represent any tree"*

```
Tree:    1
        / \
       2   3
          / \
         4   5

Preorder (Root → Left → Right) with 'N' for None:
  Visit 1:   write "1,"
  Visit 2:   write "2,"
  Left of 2: write "N,"    (null)
  Right of 2: write "N,"   (null)
  Visit 3:   write "3,"
  Visit 4:   write "4,"
  Left of 4: write "N,"
  Right of 4: write "N,"
  Visit 5:   write "5,"
  Both children of 5 → "N,N,"

Serialized: "1,2,N,N,3,4,N,N,5,N,N"

Deserialize: consume from left, use recursion:
  Read "1" → create node(1)
    Read "2" → create node(2)
      Read "N" → left of 2 is None
      Read "N" → right of 2 is None
    Read "3" → create node(3)
      ...rebuilds the tree exactly ✓
```

```python
class Codec:
    def serialize(self, root):
        result = []
        def preorder(node):
            if not node:
                result.append('N')
                return
            result.append(str(node.val))
            preorder(node.left)
            preorder(node.right)
        preorder(root)
        return ','.join(result)

    def deserialize(self, data):
        tokens = iter(data.split(','))  # use iterator for O(1) consumption
        def build():
            val = next(tokens)
            if val == 'N':
                return None             # null node
            node = TreeNode(int(val))
            node.left  = build()        # recursively build left subtree
            node.right = build()        # recursively build right subtree
            return node
        return build()
```

### 4.6 Binary Tree Maximum Path Sum
*"At each node: max contribution upward = node.val + max(0, left_gain, right_gain)"*

```
Tree:   -10
        /  \
       9    20
           /  \
          15   7

At each node, compute max ONE-DIRECTION gain (what we can offer to a parent):

  node 9:  gain = 9  (leaf)
  node 15: gain = 15 (leaf)
  node 7:  gain = 7  (leaf)

  node 20: path through 20 = 15 + 20 + 7 = 42  ← UPDATE GLOBAL MAX
            gain = 20 + max(15, 7) = 35          (can only extend ONE direction up)

  node -10: path through -10 = 9 + (-10) + 35 = 34  (less than current max 42)
             gain = -10 + max(9, 35) = 25

Answer = 42  ✓

KEY INSIGHT: A path can go: left subtree → node → right subtree
              But the node's "gain" to its parent can only go ONE direction
              (can't go both left and right AND up to parent simultaneously).
```

```python
def max_path_sum(root):
    global_max = float('-inf')

    def gain(node):
        nonlocal global_max
        if not node:
            return 0
        # max gain from left and right (use 0 if negative — just don't extend)
        left_gain  = max(gain(node.left),  0)
        right_gain = max(gain(node.right), 0)
        # Path through this node (can go left AND right)
        path_through = node.val + left_gain + right_gain
        global_max = max(global_max, path_through)
        # Return gain to parent: can only go ONE direction
        return node.val + max(left_gain, right_gain)

    gain(root)
    return global_max
```

### 4.7 Level-Order Specific Patterns

```python
# Right side view: the last node at each level
def right_side_view(root):
    if not root: return []
    result = []
    queue = deque([root])
    while queue:
        level_size = len(queue)
        for i in range(level_size):
            node = queue.popleft()
            if i == level_size - 1:     # last node at this level
                result.append(node.val)
            if node.left:  queue.append(node.left)
            if node.right: queue.append(node.right)
    return result

# Zigzag level order: alternate left-to-right and right-to-left
def zigzag_level_order(root):
    if not root: return []
    result = []
    queue = deque([root])
    left_to_right = True
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.val)
            if node.left:  queue.append(node.left)
            if node.right: queue.append(node.right)
        result.append(level if left_to_right else level[::-1])
        left_to_right = not left_to_right
    return result
```

---

## 5. Complexity Reference

| Operation               | BST (balanced) | BST (degenerate) | Notes                    |
|-------------------------|----------------|---------------   |--------------------------|
| Search                  | O(log n)       | O(n)             | Like binary search       |
| Insert                  | O(log n)       | O(n)             | Find position + link     |
| Delete                  | O(log n)       | O(n)             | 3-case deletion          |
| Min/Max                 | O(log n)       | O(n)             | Leftmost/rightmost       |
| Inorder traversal       | O(n)           | O(n)             | Always visits all nodes  |
| Level order (BFS)       | O(n)           | O(n)             | Space O(w) where w=width |
| DFS (any order)         | O(n)           | O(n)             | Space O(h) for call stack|

---

## 6. Tree Problem Decision Framework

```
          What type of tree?
          /          \
       BST           General Binary Tree
        │                    │
  Use ordering          Need level info?
  to navigate            /         \
  (LCA, kth,          YES (BFS)   NO (DFS)
   floor/ceiling)   Level order   /        \
                    Right view  Path      Structure
                    Zigzag      (sum,     (invert,
                                diameter) serialize)
                                │
                             Which DFS order?
                           /       |         \
                       PRE       IN          POST
                    (copy,    (BST sort,  (delete,
                     serial)   validate)   height,
                                          path sum)
```

---

## 7. Pattern Recognition Guide

| Problem says...                      | Think...                          |
|--------------------------------------|-----------------------------------|
| BST sorted sequence                  | Inorder traversal                 |
| Copy / serialize tree                | Preorder DFS with null markers    |
| Delete / compute from children up    | Postorder DFS                     |
| Level-by-level output                | BFS with queue + level size trick |
| Right side view                      | BFS, last node at each level      |
| Path sum (root to leaf)              | DFS with running sum              |
| Diameter / max path sum              | Postorder, track global max       |
| Mirror / symmetric / invert          | Recursive compare L with R        |
| Validate BST                         | DFS with min/max bounds           |
| LCA in BST                           | Navigate by BST ordering          |
| LCA in general tree                  | Postorder DFS, return found node  |
| Flatten tree to list                 | Preorder DFS, re-link nodes       |
| Kth smallest in BST                  | Inorder traversal, count k        |

---

## 8. Common Mistakes

```python
# Mistake 1: Wrong base case for height
if not node: return 0    # CORRECT for height
if not node: return -1   # Only if you define height as edges, not nodes

# Mistake 2: BST validation using only immediate children
if node.val > node.left.val   # WRONG — misses deeper violations
# → Always pass down min/max bounds

# Mistake 3: Forgetting to handle None in BFS
if node.left:  queue.append(node.left)   # check before appending!
if node.right: queue.append(node.right)

# Mistake 4: global_max needs explicit tracking for max path sum
# Can't just return from recursion — the max path might not include root
# Use nonlocal variable or pass a list [max_val]

# Mistake 5: LCA in general tree — forgetting a node can be its own ancestor
if root == p or root == q: return root   # A node IS its own ancestor
```

---

## 9. Must-Know Problems (Trees)

| #   | Problem                        | Pattern                        | Difficulty |
|-----|--------------------------------|--------------------------------|-----------|
| 64  | Invert Binary Tree             | DFS (preorder)                 | Easy      |
| 65  | Max Depth of Binary Tree       | DFS postorder                  | Easy      |
| 66  | Diameter of Binary Tree        | DFS, track at each node        | Easy      |
| 67  | Same Tree                      | DFS, compare both trees        | Easy      |
| 68  | Subtree of Another Tree        | DFS + Same Tree                | Easy      |
| 69  | Symmetric Tree                 | Recursive mirror check         | Easy      |
| 70  | Path Sum I / II                | DFS with running sum           | Medium    |
| 71  | Level Order Traversal          | BFS                            | Medium    |
| 72  | Right Side View                | BFS, last at each level        | Medium    |
| 73  | LCA of Binary Tree             | Postorder DFS                  | Medium    |
| 74  | Validate BST                   | DFS with min/max bounds        | Medium    |
| 75  | Kth Smallest in BST            | Inorder traversal              | Medium    |
| 76  | Construct Tree from Traversals | Recursion + index mapping      | Medium    |
| 77  | Max Path Sum                   | DFS, global max, gain function | Hard      |
| 78  | Serialize/Deserialize          | Preorder + N markers           | Hard      |
