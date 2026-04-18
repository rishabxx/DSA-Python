"""
Problem 21: Valid Anagram
Difficulty: Easy
Topic: Strings, Hash Map / Frequency Array
LeetCode: #242

═══════════════════════════════════════════════════════════════
PROBLEM STATEMENT
═══════════════════════════════════════════════════════════════
Given two strings s and t, return True if t is an anagram of s,
and False otherwise.

An ANAGRAM is a word formed by rearranging all the letters of
another word — using the same characters, the same number of times.

Constraints:
  - 1 <= s.length, t.length <= 50,000
  - s and t only contain lowercase English letters

Examples:
  "anagram", "nagaram" → True    (same letters, different order)
  "rat",     "car"      → False   ('r' ≠ 'c', 'a'='a', 't' ≠ 'r')
  "",        ""          → True   (trivially, 0 letters each)
  "a",       "ab"        → False  (different lengths → can't be anagram)

═══════════════════════════════════════════════════════════════
WHY "SAME FREQUENCY" = ANAGRAM
═══════════════════════════════════════════════════════════════
Two strings are anagrams if and only if they have the EXACT SAME
character frequencies. This is the core insight.

  "anagram" → a:3, g:1, m:1, n:1, r:1
  "nagaram" → a:3, g:1, m:1, n:1, r:1   ← identical!  → True ✓

  "rat" → r:1, a:1, t:1
  "car" → c:1, a:1, r:1   ← c ≠ t!  → False ✓

APPROACH COMPARISON:
  Method 1: Sort both → compare. O(n log n), O(n) space.
    sorted("anagram") = "aaagmnr"
    sorted("nagaram") = "aaagmnr"  → equal → True ✓

  Method 2: Counter comparison. O(n), O(1) space (26 letters fixed).
    Counter("anagram") == Counter("nagaram") → True ✓

  Method 3: 26-element array (fastest for interviews, only lowercase).
    Add counts for s, subtract for t. Check all zeros.

  All are correct; Method 3 is O(n) time and O(1) space.
"""

from collections import Counter

# ── Approach 1: Pythonic one-liner — O(n) time, O(1) space ────────────────────
def is_anagram(s: str, t: str) -> bool:
    """Compare character frequency maps directly."""
    # Counter builds a dict of char frequencies.
    # Two Counters are equal iff all keys AND values are identical.
    return Counter(s) == Counter(t)


# ── Approach 2: 26-element frequency array (interview style) ──────────────────
def is_anagram_v2(s: str, t: str) -> bool:
    """O(n) time, O(1) space using a fixed-size array of 26 slots."""
    if len(s) != len(t):
        return False    # early exit: different lengths can't be anagrams

    # freq[i] = net count of the letter (ord('a') + i).
    # Add 1 for each char in s, subtract 1 for each char in t.
    # If all frequencies are 0 at the end: same chars, same counts → anagram.
    freq = [0] * 26

    for cs, ct in zip(s, t):
        freq[ord(cs) - ord('a')] += 1   # increment for s's character
        freq[ord(ct) - ord('a')] -= 1   # decrement for t's character

    # If any frequency is non-zero, extra/missing characters exist → not anagram
    return all(x == 0 for x in freq)


# ── Approach 3: Early termination — O(n) time, O(1) space ────────────────────
def is_anagram_v3(s: str, t: str) -> bool:
    """Same idea but detect mismatch DURING traversal of t."""
    if len(s) != len(t):
        return False

    freq = [0] * 26
    for ch in s:
        freq[ord(ch) - ord('a')] += 1   # build counts from s

    for ch in t:
        freq[ord(ch) - ord('a')] -= 1   # "use up" counts for t
        if freq[ord(ch) - ord('a')] < 0:
            # t has MORE of this character than s → not an anagram.
            # Early exit: no need to check remaining characters.
            return False

    return True    # all counts fully consumed → perfect match


# ── Tests ──────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    for fn in [is_anagram, is_anagram_v2, is_anagram_v3]:
        # Standard cases
        assert fn("anagram",  "nagaram") == True
        assert fn("rat",      "car")     == False

        # Empty strings (trivially anagrams of each other)
        assert fn("",  "") == True

        # Single character
        assert fn("a", "a") == True
        assert fn("a", "b") == False

        # Different lengths (fast reject)
        assert fn("abc", "ab")  == False
        assert fn("ab",  "abc") == False

        # Repeated characters
        assert fn("aab", "aab") == True
        assert fn("aab", "abb") == False

    print("All tests passed!")
