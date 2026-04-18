"""
Problems 64-85: Trees — Complete Set

64: Invert Binary Tree                    (#226)  Easy
65: Maximum Depth of Binary Tree          (#104)  Easy
66: Diameter of Binary Tree               (#543)  Easy
67: Balanced Binary Tree                  (#110)  Easy
68: Same Tree                             (#100)  Easy
69: Subtree of Another Tree               (#572)  Easy
70: Lowest Common Ancestor of BST         (#235)  Easy
71: Binary Tree Level Order Traversal     (#102)  Medium
72: Right Side View                       (#199)  Medium
73: Count Good Nodes                      (#1448) Medium
74: Validate BST                          (#98)   Medium
75: Kth Smallest in BST                   (#230)  Medium
76: Construct BT from Preorder+Inorder    (#105)  Medium
77: Binary Tree Maximum Path Sum          (#124)  Hard
78: Serialize and Deserialize Binary Tree (#297)  Hard
79: Path Sum II                           (#113)  Medium
80: Zigzag Level Order Traversal          (#103)  Medium
81: Symmetric Tree                        (#101)  Easy
82: Flatten BT to Linked List             (#114)  Medium
83: Populating Next Right Pointers        (#116)  Medium
84: All Paths Source to Target            (#797)  Medium (graph-tree)
85: Sum Root to Leaf Numbers              (#129)  Medium
"""

import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from tree_node import TreeNode, from_level_order, to_level_order
from collections import deque
from typing import Optional


# ─── P64: Invert Binary Tree ──────────────────────────────────────────────────
def invert_tree(root: Optional[TreeNode]) -> Optional[TreeNode]:
    if not root:
        return None
    root.left, root.right = invert_tree(root.right), invert_tree(root.left)
    return root


# ─── P65: Maximum Depth ───────────────────────────────────────────────────────
def max_depth(root: Optional[TreeNode]) -> int:
    if not root:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))


# ─── P66: Diameter of Binary Tree ─────────────────────────────────────────────
def diameter_of_binary_tree(root: Optional[TreeNode]) -> int:
    res = [0]
    def dfs(node):
        if not node:
            return 0
        left = dfs(node.left)
        right = dfs(node.right)
        res[0] = max(res[0], left + right)
        return 1 + max(left, right)
    dfs(root)
    return res[0]


# ─── P67: Balanced Binary Tree ────────────────────────────────────────────────
def is_balanced(root: Optional[TreeNode]) -> bool:
    def height(node):
        if not node:
            return 0
        lh = height(node.left)
        if lh == -1:
            return -1
        rh = height(node.right)
        if rh == -1:
            return -1
        if abs(lh - rh) > 1:
            return -1
        return 1 + max(lh, rh)
    return height(root) != -1


# ─── P68: Same Tree ───────────────────────────────────────────────────────────
def is_same_tree(p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
    if not p and not q: return True
    if not p or not q or p.val != q.val: return False
    return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)


# ─── P69: Subtree of Another Tree ────────────────────────────────────────────
def is_subtree(root: Optional[TreeNode], sub: Optional[TreeNode]) -> bool:
    if not root: return False
    if is_same_tree(root, sub): return True
    return is_subtree(root.left, sub) or is_subtree(root.right, sub)


# ─── P70: LCA of BST ─────────────────────────────────────────────────────────
def lowest_common_ancestor(root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
    while root:
        if p.val < root.val and q.val < root.val:
            root = root.left
        elif p.val > root.val and q.val > root.val:
            root = root.right
        else:
            return root


# ─── P71: Level Order Traversal ──────────────────────────────────────────────
def level_order(root: Optional[TreeNode]) -> list[list[int]]:
    if not root: return []
    result, q = [], deque([root])
    while q:
        level = []
        for _ in range(len(q)):
            node = q.popleft()
            level.append(node.val)
            if node.left:  q.append(node.left)
            if node.right: q.append(node.right)
        result.append(level)
    return result


# ─── P72: Right Side View ────────────────────────────────────────────────────
def right_side_view(root: Optional[TreeNode]) -> list[int]:
    if not root: return []
    result, q = [], deque([root])
    while q:
        for i in range(len(q)):
            node = q.popleft()
            if i == len(q):   # last node in level (after pop)
                result.append(node.val)
            if node.left:  q.append(node.left)
            if node.right: q.append(node.right)
        # note: after the for loop, node is the rightmost
        result.append(node.val) if not result or result[-1] != node.val else None
    return result


def right_side_view_v2(root: Optional[TreeNode]) -> list[int]:
    """Cleaner: last node in each level."""
    result, q = [], deque([root]) if root else deque()
    while q:
        for _ in range(len(q) - 1):
            node = q.popleft()
            if node.left:  q.append(node.left)
            if node.right: q.append(node.right)
        last = q.popleft()
        if last.left:  q.append(last.left)
        if last.right: q.append(last.right)
        result.append(last.val)
    return result


# ─── P73: Count Good Nodes ───────────────────────────────────────────────────
def good_nodes(root: TreeNode) -> int:
    def dfs(node, max_so_far):
        if not node: return 0
        count = 1 if node.val >= max_so_far else 0
        m = max(max_so_far, node.val)
        return count + dfs(node.left, m) + dfs(node.right, m)
    return dfs(root, root.val)


# ─── P74: Validate BST ───────────────────────────────────────────────────────
def is_valid_bst(root: Optional[TreeNode]) -> bool:
    def validate(node, lo, hi):
        if not node: return True
        if not (lo < node.val < hi): return False
        return validate(node.left, lo, node.val) and validate(node.right, node.val, hi)
    return validate(root, float('-inf'), float('inf'))


# ─── P75: Kth Smallest in BST ────────────────────────────────────────────────
def kth_smallest(root: Optional[TreeNode], k: int) -> int:
    """Inorder traversal (left-root-right) of BST = sorted sequence."""
    stack, cur = [], root
    count = 0
    while stack or cur:
        while cur:
            stack.append(cur); cur = cur.left
        cur = stack.pop(); count += 1
        if count == k: return cur.val
        cur = cur.right


# ─── P77: Binary Tree Maximum Path Sum ───────────────────────────────────────
def max_path_sum(root: Optional[TreeNode]) -> int:
    res = [root.val]
    def dfs(node):
        if not node: return 0
        left  = max(dfs(node.left), 0)
        right = max(dfs(node.right), 0)
        res[0] = max(res[0], node.val + left + right)
        return node.val + max(left, right)
    dfs(root)
    return res[0]


# ─── P78: Serialize / Deserialize Binary Tree ─────────────────────────────────
class Codec:
    def serialize(self, root: Optional[TreeNode]) -> str:
        result = []
        def preorder(node):
            if not node:
                result.append('N'); return
            result.append(str(node.val))
            preorder(node.left)
            preorder(node.right)
        preorder(root)
        return ','.join(result)

    def deserialize(self, data: str) -> Optional[TreeNode]:
        vals = iter(data.split(','))
        def build():
            v = next(vals)
            if v == 'N': return None
            node = TreeNode(int(v))
            node.left = build()
            node.right = build()
            return node
        return build()


# ─── P81: Symmetric Tree ─────────────────────────────────────────────────────
def is_symmetric(root: Optional[TreeNode]) -> bool:
    def mirror(l, r):
        if not l and not r: return True
        if not l or not r or l.val != r.val: return False
        return mirror(l.left, r.right) and mirror(l.right, r.left)
    return mirror(root.left, root.right) if root else True


# ─── P82: Flatten BT to Linked List ─────────────────────────────────────────
def flatten(root: Optional[TreeNode]) -> None:
    """In-place. Uses Morris-like traversal (reverse postorder)."""
    cur = root
    while cur:
        if cur.left:
            # Find rightmost of left subtree
            rightmost = cur.left
            while rightmost.right:
                rightmost = rightmost.right
            rightmost.right = cur.right
            cur.right = cur.left
            cur.left = None
        cur = cur.right


# ─── P85: Sum Root to Leaf Numbers ───────────────────────────────────────────
def sum_numbers(root: Optional[TreeNode]) -> int:
    def dfs(node, running):
        if not node: return 0
        running = running * 10 + node.val
        if not node.left and not node.right:
            return running
        return dfs(node.left, running) + dfs(node.right, running)
    return dfs(root, 0)


# ─── Tests ────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    t = from_level_order([4,2,7,1,3,6,9])
    assert to_level_order(invert_tree(t)) == [4,7,2,9,6,3,1]

    assert max_depth(from_level_order([3,9,20,None,None,15,7])) == 3
    assert diameter_of_binary_tree(from_level_order([1,2,3,4,5])) == 3
    assert is_balanced(from_level_order([3,9,20,None,None,15,7])) == True
    assert is_valid_bst(from_level_order([2,1,3])) == True
    assert is_valid_bst(from_level_order([5,1,4,None,None,3,6])) == False

    # Serialize / Deserialize
    codec = Codec()
    tree = from_level_order([1,2,3,None,None,4,5])
    serialized = codec.serialize(tree)
    rebuilt = codec.deserialize(serialized)
    assert codec.serialize(rebuilt) == serialized  # round-trip stable

    assert sum_numbers(from_level_order([1,2,3])) == 25  # 12 + 13 = 25
    print("✅ All tests passed!")
