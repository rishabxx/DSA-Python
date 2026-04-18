"""
Problem 23: Longest Substring Without Repeating Characters
Difficulty: Medium
Topic: Strings, Sliding Window, HashMap
LeetCode: #3

═══════════════════════════════════════════════════════════════
PROBLEM STATEMENT
═══════════════════════════════════════════════════════════════
Given a string s, find the LENGTH of the longest substring that
contains NO repeating characters.

Constraints:
  - 0 <= s.length <= 50,000
  - s consists of English letters, digits, symbols, and spaces

Example:
  "abcabcbb" → 3    (longest is "abc")
  "bbbbb"    → 1    (longest is "b")
  "pwwkew"   → 3    (longest is "wke")
  ""         → 0    (empty string)

═══════════════════════════════════════════════════════════════
APPROACH COMPARISON
═══════════════════════════════════════════════════════════════

Brute Force — O(n³):
  Generate all substrings O(n²), check each for uniqueness O(n).
  For n=50,000 this is 125 BILLION operations. Completely impractical.

Sliding Window — O(n):
  Maintain a "window" [left, right] of the current no-repeat substring.
  Expand right one character at a time. If the new character has been
  SEEN inside the current window, jump left to one past its last occurrence.

  WHY THIS IS CORRECT:
  If we're at index `right` and char s[right] was last seen at index `prev`:
    - If prev < left: prev is outside our window → no conflict → just expand
    - If prev >= left: prev is INSIDE our window → we must shrink left

  The jump: left = max(left, prev + 1)
    The `max` is crucial! Without it, left could go BACKWARDS,
    which would incorrectly include already-removed duplicates.
    Example: s="abba"
      i=0: window=[a], char_index={a:0}
      i=1: window=[ab], char_index={a:0,b:1}
      i=2: 'b' last seen at 1 >= left=0 → left = max(0, 1+1) = 2
           window=[b], char_index={a:0,b:2}
      i=3: 'a' last seen at 0. WITHOUT max: left = 0+1 = 1 (wrong! goes back!)
           WITH max: left = max(2, 0+1) = 2 → correct, window=[ba]

═══════════════════════════════════════════════════════════════
VISUAL TRACE — s = "abcabcbb"
═══════════════════════════════════════════════════════════════

Index:  0  1  2  3  4  5  6  7
Char:   a  b  c  a  b  c  b  b

i=0 ch='a': not in window → char_index={a:0}  window=[0..0]="a"  best=1
i=1 ch='b': not in window → char_index={b:1}  window=[0..1]="ab" best=2
i=2 ch='c': not in window → char_index={c:2}  window=[0..2]="abc" best=3
i=3 ch='a': SEEN at 0, 0>=left=0 → left=0+1=1
            char_index={a:3}  window=[1..3]="bca"  best=3
i=4 ch='b': SEEN at 1, 1>=left=1 → left=1+1=2
            char_index={b:4}  window=[2..4]="cab"  best=3
i=5 ch='c': SEEN at 2, 2>=left=2 → left=2+1=3
            char_index={c:5}  window=[3..5]="abc"  best=3
i=6 ch='b': SEEN at 4, 4>=left=3 → left=4+1=5
            char_index={b:6}  window=[5..6]="cb"   best=3
i=7 ch='b': SEEN at 6, 6>=left=5 → left=6+1=7
            char_index={b:7}  window=[7..7]="b"    best=3

Answer = 3  ✓
"""

def length_of_longest_substring(s: str) -> int:
    # char_index maps each character to its most recently seen index in s
    char_index: dict[str, int] = {}
    best = 0
    left = 0   # left boundary of the current no-repeat window

    for right, ch in enumerate(s):
        # If ch was previously seen AND its last occurrence is WITHIN the window:
        if ch in char_index and char_index[ch] >= left:
            # Jump left to ONE PAST the last occurrence of ch.
            # This removes the duplicate from our window.
            left = char_index[ch] + 1

        # Update the last-seen index for this character
        char_index[ch] = right

        # Current window is s[left..right] — check if it's the longest so far
        best = max(best, right - left + 1)

    return best


# ── Tests ──────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    # Standard cases
    assert length_of_longest_substring("abcabcbb") == 3   # "abc"
    assert length_of_longest_substring("bbbbb")    == 1   # "b"
    assert length_of_longest_substring("pwwkew")   == 3   # "wke"

    # Edge cases
    assert length_of_longest_substring("") == 0           # empty string
    assert length_of_longest_substring("a") == 1          # single char
    assert length_of_longest_substring("au") == 2         # 2 unique chars

    # The tricky left-pointer case: MUST use max(left, prev+1)
    assert length_of_longest_substring("abba") == 2       # "ab" then shrinks to "ba"
    assert length_of_longest_substring("tmmzuxt") == 5    # "mzuxt" at the end

    # All unique characters
    assert length_of_longest_substring("abcdef") == 6     # entire string is the answer

    print("✅ All tests passed!")
