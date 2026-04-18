"""
Problem 35: Valid Parentheses
Difficulty: Easy
Topic: Strings, Stack
LeetCode: #20

Problem Statement:
    Given a string of brackets, determine if it's valid.
    An input string is valid if:
    - Open brackets are closed by the same type
    - Open brackets are closed in the correct order

Example:
    "()"       → True
    "()[]{}"   → True
    "(]"       → False
    "([)]"     → False

Approach: Stack
    Time:  O(n)
    Space: O(n)
"""

def is_valid(s: str) -> bool:
    stack = []
    pairs = {')': '(', ']': '[', '}': '{'}

    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in ')]}':
            if not stack or stack[-1] != pairs[ch]:
                return False
            stack.pop()

    return not stack


if __name__ == "__main__":
    assert is_valid("()")       == True
    assert is_valid("()[]{}")   == True
    assert is_valid("(]")       == False
    assert is_valid("([)]")     == False
    assert is_valid("{[]}")     == True
    assert is_valid("")         == True
    print("✅ All tests passed!")
