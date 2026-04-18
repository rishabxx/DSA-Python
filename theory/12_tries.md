# 🔡 Tries — Complete Theory Guide

---

## 1. What is a Trie?

A **Trie** (pronounced "try", from re**trie**val) is a **tree where each
path from root to a node represents a prefix** of stored strings.

Sometimes called a **prefix tree** — the name says it: it's optimized for
**prefix-based lookups** that a hash map can't do efficiently.

```
Words inserted: ["apple", "app", "ape", "bat", "ball"]

                    (root)
                   /      \
                 [a]       [b]
                  |         |
                 [p]       [a]
                / \        / \
             [p]  [e*]  [t*] [l]
              |                |
             [l]              [l*]
              |
             [e*]

* = marks END of a complete word (is_end = True)

Reading paths from root:
  root→a→p→e*          = "ape"       (is_end True at e)
  root→a→p→p→l→e*      = "apple"     (is_end True at the second e)
  root→a→p→p*          = "app"       (also ends at the second p!)
  root→b→a→t*          = "bat"
  root→b→a→l→l*        = "ball"

Key insight: "app" and "apple" SHARE the prefix nodes a→p→p.
This sharing is the trie's main advantage — only one copy of each prefix!
```

---

## 2. Trie Node & Class

```python
class TrieNode:
    def __init__(self):
        self.children: dict[str, TrieNode] = {}   # char → childNode
        self.is_end: bool = False                  # True if a word ends here

class Trie:
    def __init__(self):
        self.root = TrieNode()    # root node has no associated character
```

**Alternative: Fixed-Size Array (faster for lowercase-only)**
```python
class TrieNode:
    def __init__(self):
        self.children = [None] * 26    # index = ord(ch) - ord('a')
        self.is_end = False

# Access: node.children[ord(ch) - ord('a')]
# Faster than dict (no hashing), but uses 26 slots even if only 1 child.
```

---

## 3. Core Operations (With Code)

### 3.1 Insert
*"Walk character by character; create nodes where they don't exist; mark the final node as word-end."*

```
Insert "apple" into an empty trie:

root → [a] → [p] → [p] → [l] → [e]
                                  ↑
                             is_end = True

Now insert "app":
  Walk: root → [a] (exists) → [p] (exists) → [p] (exists)
  Mark is_end = True on the SECOND [p] node.

root → [a] → [p] → [p*] → [l] → [e*]
                ↑
           is_end True (word "app" ends here)
   AND the same node continues to [l] → [e*] for "apple"!
```

```python
def insert(self, word: str) -> None:
    node = self.root
    for ch in word:
        if ch not in node.children:
            node.children[ch] = TrieNode()   # create missing node
        node = node.children[ch]             # go deeper
    node.is_end = True   # mark end of word at the last character's node
```

### 3.2 Search (Exact Word)
*"Walk the path; return True only if we reach the exact end AND is_end is True."*

```
Search "app" (exists):
  Walk: root → [a] → [p] → [p*]   is_end=True → True ✓

Search "ap" (prefix, not a word):
  Walk: root → [a] → [p]   is_end=False → False ✗

Search "apply" (word not inserted):
  Walk: root → [a] → [p] → [p] → ? 'l' present → [l] → ? 'y' NOT in children
  → False ✗
```

```python
def search(self, word: str) -> bool:
    node = self.root
    for ch in word:
        if ch not in node.children:
            return False                  # path doesn't exist
        node = node.children[ch]
    return node.is_end   # True only if this node marks end of a complete word
```

### 3.3 Starts With (Prefix Check)
*"Same as search, but don't require is_end — any reachable node counts."*

```
startsWith("ap"):
  Walk: root → [a] → [p]   node exists → True ✓

startsWith("ba"):
  Walk: root → [b] → [a]   node exists → True ✓

startsWith("xyz"):
  Walk: root → 'x' NOT in children → False ✗
```

```python
def starts_with(self, prefix: str) -> bool:
    node = self.root
    for ch in prefix:
        if ch not in node.children:
            return False
        node = node.children[ch]
    return True   # reached here without missing any character → prefix exists
```

---

## 4. Advanced Patterns

### 4.1 Add and Search Word with Wildcards — "." matches any character
*"'.' = try ALL children recursively"*

```
Dictionary: insert "bad", "dad", "mad"

Search ".ad":
  At root, ch='.' → try ALL children: [b], [d], [m]
    [b]-path: ch='a' → node [a] found → ch='d' → node [d] found, is_end=True → True!
    (short-circuit: found at [b] branch → return True)

Search "b..":
  At root: ch='b' → node [b]
  At [b]: ch='.' → try ALL children: [a]
    [a]-path: ch='.' → try ALL: [d]
      [d]-path: is_end=True → True ✓

Search "..d":
  At root: ch='.' → try all: [b], [d], [m]
    Each leads to an 'a' node, then an 'd' node with is_end=True → True ✓
```

```python
def search_with_wildcard(self, word: str) -> bool:
    def dfs(node: TrieNode, i: int) -> bool:
        if i == len(word):
            return node.is_end   # reached end of pattern — is it a complete word?

        ch = word[i]
        if ch == '.':
            # Wildcard: try EVERY child node at this level
            return any(dfs(child, i + 1) for child in node.children.values())
        else:
            if ch not in node.children:
                return False
            return dfs(node.children[ch], i + 1)

    return dfs(self.root, 0)
```

---

### 4.2 Word Search II — Find All Dictionary Words in a Grid
*"Build trie from word list; DFS from each grid cell following trie paths"*

```
Board:        Word list: ["oath", "pea", "eat", "rain"]
o  a  a  n
e  t  a  e    Build trie:
i  h  k  r    root → [o] → [a] → [t] → [h*]
i  f  l  v         → [p] → [e] → [a*]
                    → [e] → [a] → [t*]
                    → [r] → [a] → [i] → [n*]

DFS from each cell: at each step, follow the grid character in the trie.
If the trie path doesn't exist → PRUNE entire subtree (huge speedup!).
If is_end reached → found a word!

At cell (0,0)='o':
  trie has 'o' child → follow it
  neighbors: (0,1)='a', (1,0)='e'
  (0,1)='a': trie [o]→[a] exists → follow
    (1,1)='t': [o]→[a]→[t] exists → follow
      (2,1)='h': is_end!  "oath" FOUND ✓

DFS with grid marking to avoid revisiting cells in the same path.
```

```python
def find_words(board: list[list[str]], words: list[str]) -> list[str]:
    # Build trie from word list
    root = TrieNode()
    for word in words:
        node = root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end = True
        node.word = word    # store word at end node for easy retrieval

    rows, cols = len(board), len(board[0])
    result = []

    def dfs(r: int, c: int, node: TrieNode):
        if r < 0 or r >= rows or c < 0 or c >= cols:
            return
        ch = board[r][c]
        if ch == '#' or ch not in node.children:
            return   # out of bounds, visited, or no matching trie path → prune

        next_node = node.children[ch]
        if hasattr(next_node, 'word') and next_node.word:
            result.append(next_node.word)
            next_node.word = None   # de-duplicate: don't add same word twice

        board[r][c] = '#'  # mark as visited for this DFS path
        for dr, dc in [(0,1),(0,-1),(1,0),(-1,0)]:
            dfs(r+dr, c+dc, next_node)
        board[r][c] = ch   # restore (backtrack)

    for r in range(rows):
        for c in range(cols):
            dfs(r, c, root)

    return result
```

---

### 4.3 Longest Common Prefix
*"Walk the trie until a node has multiple children OR is a word end"*

```
words = ["flower", "flow", "flight"]
Insert all, then traverse from root:
  [f] → only child → [l] → only child → [o] (but also [i] from "flight"!)
  At [l], we have two children: [o] and [i] → STOP!
  Path so far: "fl" = longest common prefix ✓

Simpler approach without full trie:
  Sort words lexicographically → compare first and last only!
  ["flight", "flow", "flower"] sorted
  Compare "flight" vs "flower": common = "fl"
  → LCP = "fl"  ✓  (O(n log n + L))
```

---

## 5. Complexity Reference

```
┌─────────────────────┬───────────┬────────────────────────────────────┐
│ Operation           │ Time      │ Space                              │
├─────────────────────┼───────────┼────────────────────────────────────┤
│ Insert word         │ O(L)      │ O(L) new nodes in worst case       │
│ Search exact word   │ O(L)      │ O(1) — no extra space during search│
│ Prefix check        │ O(P)      │ O(1)                               │
│ Build trie (N words)│ O(N×L)    │ O(N×L) total nodes                 │
│ Wildcard DFS search │ O(L×26^L) │ O(L) recursion depth               │
│ Word Search II      │ O(M×4^L)  │ O(N×L) for trie                   │
└─────────────────────┴───────────┴────────────────────────────────────┘
L = average word length, N = number of words, M = grid cells
```

---

## 6. Trie vs HashMap

| Feature                   | Trie              | HashMap/Set             |
|---------------------------|-------------------|-------------------------|
| Exact word lookup         | O(L)              | O(L) average            |
| Prefix search             | **O(P)** ✓✓       | O(N×L) — scan all words |
| Autocomplete              | **Natural** ✓✓    | Requires scanning/sorting|
| Space                     | O(N×L)            | O(N×L)                  |
| Implementation complexity | Higher            | Simple                  |

**Use Trie when**: prefix queries, autocomplete, "starts with" checks, Word Search II.
**Use HashMap when**: exact lookups only, simpler code preferred.

---

## 7. Pattern Recognition Guide

| Problem says...                               | Think...                          |
|-----------------------------------------------|-----------------------------------|
| Insert/search words, check prefix             | Implement Trie                    |
| Words with wildcard '.' pattern               | Trie + DFS for '.'                |
| Find all dictionary words in grid             | Trie + Grid DFS (Word Search II)  |
| Autocomplete / type-ahead suggestions         | Trie + DFS to collect leaf words  |
| Longest common prefix of word list            | Trie traversal or sort + compare  |
| Maximum XOR of two numbers                    | Binary Trie (MSB to LSB)          |

---

## 8. Must-Know Problems (Tries)

| #   | Problem                              | Pattern                         | Difficulty |
|-----|--------------------------------------|---------------------------------|-----------|
| 187 | Implement Trie (Prefix Tree)         | Basic insert/search/startsWith  | Medium    |
| 188 | Add and Search Word                  | Trie + DFS for '.' wildcard     | Medium    |
| 189 | Word Search II                       | Trie + Grid DFS + backtrack     | Hard      |
| 190 | Design Search Autocomplete System    | Trie + DFS + frequency sort     | Hard      |
| 191 | Replace Words                        | Trie prefix match in sentence   | Medium    |
| 192 | Maximum XOR of Two Numbers           | Binary Trie (bit by bit)        | Medium    |
