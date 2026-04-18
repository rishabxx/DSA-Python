# 📚 Stacks & Queues — Complete Theory Guide

---

## 1. Stack — Last In, First Out (LIFO)

A stack follows the LIFO principle: **the last element pushed is the first one popped**.
Think of a stack of plates — you add and remove from the top only.

```
Operations:
  PUSH 1 → PUSH 2 → PUSH 3 → POP → POP

         ┌───┐         ┌───┐
  TOP →  │ 3 │  POP→  │   │  POP→  (2 removed, 1 remains)
         ├───┤         ├───┤
         │ 2 │         │ 2 │
         ├───┤         ├───┤
         │ 1 │         │ 1 │
         └───┘         └───┘

All stack operations are O(1): push, pop, peek (look at top without removing)
```

**Memory model — How recursion uses the call stack:**
```
def factorial(n):
    if n == 1: return 1
    return n * factorial(n-1)

factorial(3):
  ┌──────────────────┐
  │ factorial(3)     │ ← top of call stack
  ├──────────────────┤
  │ factorial(2)     │
  ├──────────────────┤
  │ factorial(1)→ 1  │
  └──────────────────┘

Each function call PUSHES a frame. Return POPS it.
Stack overflow = too many frames (too deep recursion).
```

```python
# Python — use list as a stack (O(1) append/pop from end)
stack = []
stack.append(1)    # push
stack.append(2)
stack.append(3)
top = stack[-1]    # peek — O(1)
val = stack.pop()  # pop: returns 3 — O(1)

# ⚠️ NEVER use list.pop(0) — that's O(n)! Use deque for queue.
```

---

## 2. Queue — First In, First Out (FIFO)

A queue follows FIFO: **the first element in is the first one out**.
Think of a line at a coffee shop — customers are served in order of arrival.

```
ENQUEUE (add to back):     DEQUEUE (remove from front):
  ┌───┬───┬───┐             ┌───┬───┐
  │ 1 │ 2 │ 3 │  DEQUEUE→  │ 2 │ 3 │   (1 removed — was first in)
  └───┴───┴───┘             └───┴───┘
  ↑front       ↑back
  "1 gets served first!"
```

```python
from collections import deque   # ALWAYS use deque for queues (not list!)

q = deque()
q.append(1)        # enqueue to back   O(1)
q.append(2)
q.append(3)
front = q[0]       # peek front without removing
val = q.popleft()  # dequeue from front  O(1)

# Why not list for queue?
# list.pop(0) is O(n) — it shifts ALL elements left after removing element 0.
# deque.popleft() is O(1) — it's a doubly linked list under the hood.
```

---

## 3. Deque (Double-Ended Queue)

A deque allows **O(1) push/pop from BOTH ends**.
It's the Swiss Army knife of linear data structures.

```python
from collections import deque

d = deque()
d.append(x)       # add to right    O(1)
d.appendleft(x)   # add to left     O(1)
d.pop()           # remove from right O(1)
d.popleft()       # remove from left  O(1)
d[0]              # peek left  O(1)
d[-1]             # peek right O(1)

# Useful maxlen parameter — auto-discards when full:
last_k = deque(maxlen=k)   # automatically removes oldest when new added
```

**Use deque for:**
- BFS queue (use `.append()` and `.popleft()`)
- Sliding window max/min (monotonic deque)
- LRU cache (also needs a HashMap alongside)

---

## 4. Core Patterns (Deep Dives)

### 4.1 Valid Parentheses
*"When you see an opener, PUSH it. When you see a closer, POP and MATCH."*

```
Input: "({[]})"

Stack evolution:
  '(' → push '('     stack: ['(']
  '{' → push '{'     stack: ['(', '{']
  '[' → push '['     stack: ['(', '{', '[']
  ']' → pop '[', does '[' match ']'? YES ✓  stack: ['(', '{']
  '}' → pop '{', does '{' match '}'? YES ✓  stack: ['(']
  ')' → pop '(', does '(' match ')'? YES ✓  stack: []
  At end, stack is empty → VALID ✓

FAIL cases:
  "{]"  → pop '{', check '{' vs ']' → NO MATCH → False
  "(("  → end of string, stack not empty → False
  "]"   → nothing to pop (stack empty) → False

Matching pairs: '(' → ')', '{' → '}', '[' → ']'
```

```python
def is_valid(s: str) -> bool:
    stack = []
    matching = {')': '(', '}': '{', ']': '['}   # closer → opener

    for ch in s:
        if ch in '({[':
            stack.append(ch)          # push all openers
        elif ch in ')}]':
            if not stack or stack[-1] != matching[ch]:
                return False          # no matching opener for this closer
            stack.pop()               # pop the matched opener

    return len(stack) == 0           # valid only if all openers were closed
```

---

### 4.2 Monotonic Stack
*"Maintain a stack that's always sorted — enables O(1) access to next greater/smaller element"*

**There are two types:**
- **Monotonic Decreasing Stack**: items decrease from bottom to top.
  Used for "next GREATER element to the right" problems.
- **Monotonic Increasing Stack**: items increase from bottom to top.
  Used for "next SMALLER element" or "largest rectangle" problems.

#### 4.2.1 Daily Temperatures (Next Greater Element)
```
temps:   [73, 74, 75, 71, 69, 72, 76, 73]
answer:  [ 1,  1,  4,  2,  1,  1,  0,  0]

Stack stores INDICES of temperatures still "waiting" for a warmer day.
We maintain monotonic DECREASING order of temperatures in the stack.

When we find a temperature HOTTER than the stack's top,
we've found that top's "next warmer day" → pop and record the gap.

i=0 T=73: stack empty → push 0            stack: [0]
i=1 T=74: 74>73(index 0) → pop 0, ans[0]=1-0=1; push 1   stack: [1]
i=2 T=75: 75>74(index 1) → pop 1, ans[1]=2-1=1; push 2   stack: [2]
i=3 T=71: 71<75(index 2) → don't pop, push 3              stack: [2,3]
i=4 T=69: 69<71(index 3) → push 4                          stack: [2,3,4]
i=5 T=72: 72>69(index 4) → pop 4, ans[4]=5-4=1
           72>71(index 3) → pop 3, ans[3]=5-3=2
           72<75(index 2) → stop, push 5                   stack: [2,5]
i=6 T=76: 76>72(index 5) → pop 5, ans[5]=6-5=1
           76>75(index 2) → pop 2, ans[2]=6-2=4; push 6   stack: [6]
i=7 T=73: 73<76(index 6) → push 7                          stack: [6,7]

Remaining in stack → never found a warmer day → ans stays 0.
Final: [1, 1, 4, 2, 1, 1, 0, 0]  ✓
```

```python
def daily_temperatures(temperatures: list[int]) -> list[int]:
    n = len(temperatures)
    ans = [0] * n
    stack = []  # stores indices; temperatures at those indices are decreasing

    for i, temp in enumerate(temperatures):
        # Pop all indices whose temperatures are LESS THAN current temp
        # (current day is their "next warmer day")
        while stack and temperatures[stack[-1]] < temp:
            j = stack.pop()
            ans[j] = i - j      # how many days to wait = i - j
        stack.append(i)         # push current index (still waiting for warmer day)

    # Any indices remaining in stack have ans=0 (no warmer day found)
    return ans
```

#### 4.2.2 Largest Rectangle in Histogram
```
heights: [2, 1, 5, 6, 2, 3]

For each bar, the largest rectangle using that bar as the SHORTEST bar
extends left until a shorter bar is found, and right until a shorter bar is found.

Use a monotonic INCREASING stack (stores indices of increasing heights).
When we pop (found a shorter bar on the right), we compute rectangle area.

         ╔═╗
         ║6║
      ╔═╗║ ║
      ║5║║ ║  ╔═╗
╔═╗   ║ ║║ ║  ║3║
║2║╔═╗║ ║║ ║╔═╗║ ║
║ ║║1║║ ║║ ║║2║║ ║
  0  1  2  3  4  5

Stack (monotonic increasing heights):
  push 0(h=2): stack=[0]
  h[1]=1 < h[0]=2 → POP 0: width=1-(−1)−1=1, area=2×1=2; stack=[]
  push 1(h=1): stack=[1]
  push 2(h=5): stack=[1,2]
  push 3(h=6): stack=[1,2,3]
  h[4]=2 < h[3]=6 → POP 3: width=4−(2)−1=1, area=6×1=6
  h[4]=2 < h[2]=5 → POP 2: width=4−(1)−1=2, area=5×2=10  ← MAX
  h[4]=2 > h[1]=1 → stop; push 4
  push 5(h=3): stack=[1,4,5]
  End of bars: pop remaining
    POP 5: width=6−(4)−1=1, area=3×1=3
    POP 4: width=6−(1)−1=4, area=2×4=8
    POP 1: width=6−(−1)−1=6, area=1×6=6
  Max area = 10  ✓
```

```python
def largest_rectangle_area(heights: list[int]) -> int:
    stack = []    # stores indices; heights at indices are monotonic increasing
    max_area = 0
    # Append 0 as sentinel to flush remaining items at the end
    extended = heights + [0]

    for i, h in enumerate(extended):
        while stack and extended[stack[-1]] > h:
            height = extended[stack.pop()]
            # Width: from one past the new stack top to current position - 1
            width = i if not stack else i - stack[-1] - 1
            max_area = max(max_area, height * width)
        stack.append(i)

    return max_area
```

---

### 4.3 Min Stack
*"Track both the data AND the minimum at every stack state"*

```
Key insight: maintain a PARALLEL min stack alongside the data stack.
At each push, record what the minimum IS at that point.
At each pop, both stacks shrink together → min history preserved.

Operations: push(5), push(3), push(7), pop(), getMin()

data_stack: [5]  → [5,3]  → [5,3,7]  → [5,3]
min_stack:  [5]  → [5,3]  → [5,3,3]  → [5,3]
                              ↑
                    7 was pushed but min is still 3, so we push 3 again.
                    This way, whenever we pop from data_stack,
                    we also pop from min_stack and the min is still correct.

After pop(): data=[5,3], min_stack=[5,3]
getMin() = min_stack[-1] = 3  ✓
```

```python
class MinStack:
    def __init__(self):
        self.stack = []       # stores actual values
        self.min_stack = []   # stores the CURRENT MIN at each push

    def push(self, val: int) -> None:
        self.stack.append(val)
        # New minimum: either val itself, or the previous minimum
        current_min = val if not self.min_stack else min(val, self.min_stack[-1])
        self.min_stack.append(current_min)

    def pop(self) -> None:
        self.stack.pop()
        self.min_stack.pop()   # pop both in sync

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min_stack[-1]   # O(1) — always pre-computed!
```

---

### 4.4 Sliding Window Maximum (Monotonic Deque)
*"At any moment the front of the deque holds the index of the current window's maximum"*

```
nums = [1, 3, -1, -3, 5, 3, 6, 7]   k=3

Deque stores INDICES. Maintain deque so values are DECREASING (front = max).
  Remove from BACK if new element >= back element (new one is better — more recent & larger).
  Remove from FRONT if front index has fallen outside the window.

i=0: deque=[]  → push 0                         deque=[0]
i=1: 3>1 → pop 0, push 1                        deque=[1]
i=2: -1<3 → push 2                              deque=[1,2]
     window [0..2]: ans.append(nums[deque[0]]) = nums[1] = 3  ✓

i=3: -3<-1 → push 3                             deque=[1,2,3]
     window [1..3]: front=1 still in window; ans.append(nums[1])=3  ✓

i=4: 5>-3→pop3; 5>-1→pop2; 5>3→pop1; push 4    deque=[4]
     window [2..4]: ans.append(nums[4])=5  ✓

i=5: 3<5 → push 5                               deque=[4,5]
     window [3..5]: front=4, 4>3(left=3) → ok; ans.append(nums[4])=5  ✓

i=6: 6>3→pop5; 6>5→pop4; push 6                 deque=[6]
     window [4..6]: ans.append(nums[6])=6  ✓

i=7: 7>6→pop6; push 7                           deque=[7]
     window [5..7]: ans.append(nums[7])=7  ✓

Result: [3, 3, 5, 5, 6, 7]  ✓
Each element is pushed and popped at most once → O(n) total!
```

```python
from collections import deque

def max_sliding_window(nums: list[int], k: int) -> list[int]:
    result = []
    dq = deque()   # stores indices; corresponding values are decreasing

    for i, num in enumerate(nums):
        # Remove from front if it's outside the window [i-k+1, i]
        while dq and dq[0] < i - k + 1:
            dq.popleft()

        # Remove from back while back's value is < current (useless — current is newer AND bigger)
        while dq and nums[dq[-1]] < num:
            dq.pop()

        dq.append(i)    # current index always goes to back

        # Window is full once we've processed k elements
        if i >= k - 1:
            result.append(nums[dq[0]])   # front = max of current window

    return result
```

---

### 4.5 Evaluate Reverse Polish Notation (RPN)
*"Numbers → push; Operators → pop TWO, compute, push result"*

```
Tokens: ["2", "1", "+", "3", "*"]
Equivalent infix: (2 + 1) * 3 = 9

"2" → push         stack: [2]
"1" → push         stack: [2, 1]
"+" → pop b=1, a=2 → a+b=3, push 3   stack: [3]
"3" → push         stack: [3, 3]
"*" → pop b=3, a=3 → a*b=9, push 9   stack: [9]
Answer: 9  ✓

ORDER MATTERS for subtraction and division!
  pop() gives the SECOND operand (b), next pop() gives FIRST operand (a)
  For "6 2 /": pop b=2, pop a=6 → a/b = 6/2 = 3  (NOT 2/6!)
```

```python
def eval_rpn(tokens: list[str]) -> int:
    stack = []
    operators = {'+', '-', '*', '/'}

    for token in tokens:
        if token not in operators:
            stack.append(int(token))   # number → push
        else:
            b = stack.pop()            # SECOND operand (top of stack)
            a = stack.pop()            # FIRST operand
            if   token == '+': stack.append(a + b)
            elif token == '-': stack.append(a - b)
            elif token == '*': stack.append(a * b)
            elif token == '/': stack.append(int(a / b))  # truncate toward zero

    return stack[0]   # final result
```

---

### 4.6 Decode String
*"Stack-based: when you see ']', pop back to '[' and repeat the string"*

```
s = "3[a2[c]]"

'3' → push 3          stack: [3]
'[' → push '['        stack: [3, '[']
'a' → push 'a'        stack: [3, '[', 'a']
'2' → push 2          stack: [3, '[', 'a', 2]
'[' → push '['        stack: [3, '[', 'a', 2, '[']
'c' → push 'c'        stack: [3, '[', 'a', 2, '[', 'c']
']' → pop until '[': collect ['c'] → join → "c"
      pop the number before '[': k=2
      repeat: "cc"
      push "cc"        stack: [3, '[', 'a', 'cc']
']' → pop until '[': collect ['a', 'cc'] → join → "acc"
      pop k=3
      repeat: "accaccacc"
      push result

Answer: "accaccacc"  ✓
```

```python
def decode_string(s: str) -> str:
    stack = []
    current_string = ""
    current_num = 0

    for ch in s:
        if ch.isdigit():
            current_num = current_num * 10 + int(ch)  # handle multi-digit numbers
        elif ch == '[':
            # Save the current state before starting a nested repetition
            stack.append((current_string, current_num))
            current_string = ""      # reset for the inner encoded part
            current_num = 0
        elif ch == ']':
            # Pop saved state, repeat the current string k times
            prev_string, k = stack.pop()
            current_string = prev_string + k * current_string
        else:
            current_string += ch   # regular character → just append

    return current_string
```

---

## 5. Stack vs Queue: Decision Guide

```
┌─────────────────────────────────┬────────────────────────────────────┐
│ Use STACK (LIFO) when...        │ Use QUEUE (FIFO) when...           │
├─────────────────────────────────┼────────────────────────────────────┤
│ "Undo" or "backtrack" semantics │ "Process in arrival order"         │
│ Matching brackets/tags          │ BFS (shortest path, level order)   │
│ DFS (explicit, non-recursive)   │ Multi-source spreading (rot, fire) │
│ Monotonic next-greater-element  │ Task scheduling / print queue      │
│ Function call simulation        │ Sliding window (monotonic deque)   │
│ Expression evaluation (RPN)     │ Producer-consumer patterns         │
│ Tracking minimum/maximum        │ Cache eviction (FIFO cache)        │
└─────────────────────────────────┴────────────────────────────────────┘
```

---

## 6. Complexity Reference

| Data Structure | Push/Enqueue | Pop/Dequeue | Peek  | Search |
|----------------|-------------|-------------|-------|--------|
| Stack (list)   | O(1) amort. | O(1)        | O(1)  | O(n)   |
| Queue (deque)  | O(1)        | O(1)        | O(1)  | O(n)   |
| Deque          | O(1) both   | O(1) both   | O(1)  | O(n)   |
| Min Stack      | O(1)        | O(1)        | O(1)  | O(n)   |
| Monotonic Stack| O(1) amort. | O(1)        | O(1)  | O(n)   |

---

## 7. Pattern Recognition Guide

| Problem says...                           | Think...                             |
|-------------------------------------------|--------------------------------------|
| Matching brackets / balanced string       | Stack: push openers, match closers   |
| "Next greater element" to the right       | Monotonic Decreasing Stack           |
| "Previous smaller element"                | Monotonic Increasing Stack           |
| Largest rectangle in histogram            | Monotonic Increasing Stack           |
| Sliding window max/min                    | Monotonic Deque                      |
| Track minimum in O(1)                     | Min Stack (parallel min tracking)    |
| Evaluate expression (RPN / postfix)       | Stack                                |
| Decode / repeat string patterns           | Stack for nesting                    |
| Level-order traversal / BFS               | Queue (deque)                        |
| Undo / redo operations                    | Stack                                |

---

## 8. Common Mistakes

```python
# Mistake 1: Using list for queue (O(n) popleft)
# WRONG:
queue = []
queue.append(x)
queue.pop(0)     # O(n)! Don't do this.

# CORRECT:
from collections import deque
queue = deque()
queue.append(x)
queue.popleft()  # O(1)

# Mistake 2: Checking top before popping
# Always verify stack is not empty before pop/peek:
if stack:
    top = stack[-1]

# Mistake 3: Wrong operand order in RPN
b = stack.pop()   # second operand
a = stack.pop()   # first operand
result = a - b    # NOT b - a !

# Mistake 4: Missing the monotonic deque index check
while dq and dq[0] < i - k + 1:   # ← must check BEFORE using dq[0]
    dq.popleft()
```

---

## 9. Must-Know Problems (Stacks & Queues)

| #   | Problem                          | Pattern                              | Difficulty |
|-----|----------------------------------|--------------------------------------|-----------|
| 51  | Valid Parentheses                | Stack: push/match                    | Easy      |
| 52  | Min Stack                        | Two-stack (data + running min)       | Medium    |
| 53  | Evaluate RPN                     | Stack                                | Medium    |
| 54  | Daily Temperatures               | Monotonic Decreasing Stack           | Medium    |
| 55  | Next Greater Element             | Monotonic Stack (circular)           | Medium    |
| 56  | Car Fleet                        | Monotonic Stack                      | Medium    |
| 57  | Largest Rectangle in Histogram   | Monotonic Increasing Stack           | Hard      |
| 58  | Trapping Rain Water (stack)      | Monotonic Stack                      | Hard      |
| 59  | Sliding Window Maximum           | Monotonic Deque                      | Hard      |
| 60  | Decode String                    | Stack for nesting                    | Medium    |
| 61  | Basic Calculator                 | Stack + sign tracking                | Hard      |
