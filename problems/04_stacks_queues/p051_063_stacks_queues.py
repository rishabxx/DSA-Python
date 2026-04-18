"""
Problems 51-63: Stacks & Queues

51: Min Stack                         (#155)  Easy
52: Evaluate Reverse Polish Notation  (#150)  Medium
53: Daily Temperatures                (#739)  Medium
54: Largest Rectangle in Histogram    (#84)   Hard
55: Car Fleet                         (#853)  Medium
56: Implement Queue Using Stacks      (#232)  Easy
57: Implement Stack Using Queues      (#225)  Easy
58: Sliding Window Maximum            (#239)  Hard
59: Basic Calculator II               (#227)  Medium
60: Next Greater Element I            (#496)  Easy
61: Next Greater Element II           (#503)  Medium
62: Decode String                     (#394)  Medium
63: Asteroid Collision                (#735)  Medium
"""

from collections import deque


# ─── P51: Min Stack ───────────────────────────────────────────────────────────
class MinStack:
    """Stack that supports push, pop, top, and getMin in O(1)."""
    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        min_val = min(val, self.min_stack[-1] if self.min_stack else val)
        self.min_stack.append(min_val)

    def pop(self) -> None:
        self.stack.pop()
        self.min_stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min_stack[-1]


# ─── P52: Evaluate RPN ────────────────────────────────────────────────────────
def eval_rpn(tokens: list[str]) -> int:
    stack = []
    ops = {
        '+': lambda a, b: a + b,
        '-': lambda a, b: a - b,
        '*': lambda a, b: a * b,
        '/': lambda a, b: int(a / b),   # truncate toward zero
    }
    for tok in tokens:
        if tok in ops:
            b, a = stack.pop(), stack.pop()
            stack.append(ops[tok](a, b))
        else:
            stack.append(int(tok))
    return stack[0]


# ─── P53: Daily Temperatures ──────────────────────────────────────────────────
def daily_temperatures(temps: list[int]) -> list[int]:
    """Monotonic decreasing stack stores (temp, index)."""
    result = [0] * len(temps)
    stack = []  # (temperature, index) — decreasing

    for i, t in enumerate(temps):
        while stack and t > stack[-1][0]:
            _, j = stack.pop()
            result[j] = i - j
        stack.append((t, i))

    return result


# ─── P54: Largest Rectangle in Histogram ─────────────────────────────────────
def largest_rectangle_area(heights: list[int]) -> int:
    """Monotonic increasing stack."""
    stack = []  # (index, height)
    max_area = 0
    heights = heights + [0]   # Sentinel to flush stack

    for i, h in enumerate(heights):
        start = i
        while stack and stack[-1][1] > h:
            idx, height = stack.pop()
            max_area = max(max_area, height * (i - idx))
            start = idx
        stack.append((start, h))

    return max_area


# ─── P55: Car Fleet ───────────────────────────────────────────────────────────
def car_fleet(target: int, position: list[int], speed: list[int]) -> int:
    """Sort by position desc; if car behind arrives no sooner, it joins fleet."""
    pairs = sorted(zip(position, speed), reverse=True)
    stack = []

    for pos, spd in pairs:
        time = (target - pos) / spd
        if not stack or time > stack[-1]:
            stack.append(time)   # New fleet

    return len(stack)


# ─── P56: Queue using Two Stacks ─────────────────────────────────────────────
class MyQueue:
    def __init__(self):
        self.inbox = []   # push here
        self.outbox = []  # pop from here

    def push(self, x: int) -> None:
        self.inbox.append(x)

    def pop(self) -> int:
        self._transfer()
        return self.outbox.pop()

    def peek(self) -> int:
        self._transfer()
        return self.outbox[-1]

    def empty(self) -> bool:
        return not self.inbox and not self.outbox

    def _transfer(self) -> None:
        if not self.outbox:
            while self.inbox:
                self.outbox.append(self.inbox.pop())


# ─── P58: Sliding Window Maximum (Deque) ─────────────────────────────────────
def max_sliding_window(nums: list[int], k: int) -> list[int]:
    """Monotonic deque stores indices in decreasing value order."""
    dq = deque()   # indices
    result = []

    for i, num in enumerate(nums):
        # Remove elements outside window
        while dq and dq[0] < i - k + 1:
            dq.popleft()
        # Remove smaller elements from back
        while dq and nums[dq[-1]] < num:
            dq.pop()
        dq.append(i)
        if i >= k - 1:
            result.append(nums[dq[0]])

    return result


# ─── P59: Basic Calculator II ─────────────────────────────────────────────────
def calculate(s: str) -> int:
    stack, num, sign = [], 0, '+'
    for i, ch in enumerate(s):
        if ch.isdigit():
            num = num * 10 + int(ch)
        if (not ch.isdigit() and ch != ' ') or i == len(s) - 1:
            if sign == '+': stack.append(num)
            elif sign == '-': stack.append(-num)
            elif sign == '*': stack.append(stack.pop() * num)
            elif sign == '/': stack.append(int(stack.pop() / num))
            sign = ch
            num = 0
    return sum(stack)


# ─── P62: Decode String ───────────────────────────────────────────────────────
def decode_string(s: str) -> str:
    stack = []
    cur_str = ""
    cur_num = 0
    for ch in s:
        if ch.isdigit():
            cur_num = cur_num * 10 + int(ch)
        elif ch == '[':
            stack.append((cur_str, cur_num))
            cur_str, cur_num = "", 0
        elif ch == ']':
            prev_str, num = stack.pop()
            cur_str = prev_str + cur_str * num
        else:
            cur_str += ch
    return cur_str


# ─── P63: Asteroid Collision ──────────────────────────────────────────────────
def asteroid_collision(asteroids: list[int]) -> list[int]:
    stack = []
    for a in asteroids:
        alive = True
        while alive and a < 0 and stack and stack[-1] > 0:
            if stack[-1] < -a:
                stack.pop()
            elif stack[-1] == -a:
                stack.pop()
                alive = False
            else:
                alive = False
        if alive:
            stack.append(a)
    return stack


# ─── Tests ────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    ms = MinStack()
    ms.push(-2); ms.push(0); ms.push(-3)
    assert ms.getMin() == -3
    ms.pop()
    assert ms.top() == 0 and ms.getMin() == -2

    assert eval_rpn(["2","1","+","3","*"]) == 9
    assert daily_temperatures([73,74,75,71,69,72,76,73]) == [1,1,4,2,1,1,0,0]
    assert largest_rectangle_area([2,1,5,6,2,3]) == 10
    assert car_fleet(12, [10,8,0,5,3], [2,4,1,1,3]) == 3
    assert max_sliding_window([1,3,-1,-3,5,3,6,7], 3) == [3,3,5,5,6,7]
    assert calculate("3+2*2") == 7
    assert decode_string("3[a]2[bc]") == "aaabcbc"
    assert asteroid_collision([5, 10, -5]) == [5, 10]
    print("✅ All tests passed!")
