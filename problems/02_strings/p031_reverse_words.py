"""
Problem 31: Reverse Words in a String
Difficulty: Medium
Topic: Strings
LeetCode: #151

Problem Statement:
    Given a string s, reverse the order of words.
    A word is a sequence of non-space characters.
    Words may be separated by multiple spaces; output has single spaces.

Example:
    "the sky is blue"  → "blue is sky the"
    "  hello world  "  → "world hello"
    "a good   example" → "example good a"

Approach 1: Pythonic split + reverse
Approach 2: Manual (for interview understanding)
    Time:  O(n), Space: O(n)
"""

def reverse_words(s: str) -> str:
    return " ".join(s.split()[::-1])


# Manual in-place approach (good for interviews asking "without split")
def reverse_words_manual(s: str) -> str:
    chars = list(s.strip())
    n = len(chars)

    def reverse(lo, hi):
        while lo < hi:
            chars[lo], chars[hi] = chars[hi], chars[lo]
            lo += 1; hi -= 1

    # Step 1: reverse entire string
    reverse(0, n - 1)

    # Step 2: reverse each word
    start = 0
    for i in range(n + 1):
        if i == n or chars[i] == ' ':
            reverse(start, i - 1)
            start = i + 1

    # Step 3: clean up multiple spaces
    return " ".join("".join(chars).split())


if __name__ == "__main__":
    assert reverse_words("the sky is blue")   == "blue is sky the"
    assert reverse_words("  hello world  ")   == "world hello"
    assert reverse_words("a good   example")  == "example good a"
    print("✅ All tests passed!")
