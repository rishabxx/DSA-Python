"""
Problem 28: Longest Palindromic Substring
Difficulty: Medium
Topic: Strings, Expand Around Center
LeetCode: #5

═══════════════════════════════════════════════════════════════
PROBLEM STATEMENT
═══════════════════════════════════════════════════════════════
Given a string s, return the longest substring that is a palindrome.
(A palindrome reads the same forwards and backwards.)

Constraints:
  - 1 <= s.length <= 1000
  - s consists of digits and English letters

Examples:
  "babad"  → "bab" or "aba"   (both are valid, return either)
  "cbbd"   → "bb"
  "a"      → "a"
  "racecar"→ "racecar"        (entire string is a palindrome)

═══════════════════════════════════════════════════════════════
APPROACH COMPARISON
═══════════════════════════════════════════════════════════════

Brute Force — O(n³):
  Generate all O(n²) substrings, check each if it's a palindrome O(n).
  For n=1000: 1 billion operations. Way too slow.

DP Table — O(n²) time, O(n²) space:
  dp[i][j] = True if s[i..j] is a palindrome.
  Base: dp[i][i] = True, dp[i][i+1] = (s[i]==s[i+1]).
  Recurrence: dp[i][j] = (s[i]==s[j]) and dp[i+1][j-1].
  Works but uses O(n²) space.

Expand Around Center — O(n²) time, O(1) space: ← BEST for interviews!
  Every palindrome has a center:
    Odd length: center is a single character ("racecar" → 'e', index 3)
    Even length: center is between two characters ("abba" → between b's, idx 1-2)
  For each of the 2n-1 centers, expand outward while characters match.
  Track the longest expansion found.

Manacher's Algorithm — O(n) time, O(n) space:
  Optimal but complex. Rarely needed in interviews.

═══════════════════════════════════════════════════════════════
WHY 2n-1 CENTERS?
═══════════════════════════════════════════════════════════════
For a string of length n:
  - n centers for odd palindromes (centered AT each character)
  - n-1 centers for even palindromes (centered BETWEEN adjacent chars)
  Total: n + (n-1) = 2n-1 centers to check.

  "abcba"  — 5 characters → 9 centers:
    Odd:  a|b|c|b|a   (centering at each of 5 chars)
    Even: _a_b_c_b_a  (centering between each adjacent pair, 4 gaps)

  "abba"  — 4 characters → 7 centers:
    Odd centers: a(0), b(1), b(2), a(3)
    Even centers: a-b(0-1), b-b(1-2), b-a(2-3)
    From center b-b (even, idx 1-2): expand → s[1]=='b'==s[2] ✓
      → s[0]=='a'==s[3] ✓  → out of bounds → palindrome is "abba"!

═══════════════════════════════════════════════════════════════
VISUAL TRACE — s = "babad"
═══════════════════════════════════════════════════════════════
Index:    0  1  2  3  4
Char:     b  a  b  a  d

Center at 0 (b): expand(0,0)
  s[0]='b'==s[0]: start. Immediately out (l=-1) → palindrome="b" length=1

Center at 1 (a): expand(1,1)
  l=1,r=1: 'a'=='a' → l=0,r=2
  l=0,r=2: s[0]='b'==s[2]='b' → l=-1,r=3
  l=-1 → stop. Return s[0..2]="bab" length=3  ← NEW BEST!

Center at 2 (b): expand(2,2)
  l=2,r=2 → l=1,r=3: s[1]='a'==s[3]='a' → l=0,r=4
  l=0,r=4: s[0]='b' ≠ s[4]='d' → STOP!
  Return s[1..3]="aba" length=3 == current best (no update by len)

Center at 3 (a): expand(3,3)
  l=3,r=3 → l=2,r=4: s[2]='b' ≠ s[4]='d' → STOP!
  Return "a" length=1

Center at 4 (d): expand(4,4) → "d" length=1

Even centers (gaps between characters):
  expand(0,1): s[0]='b' ≠ s[1]='a' → "b"? No — returns s[0+1:1]="" length=0
  expand(1,2): s[1]='a' ≠ s[2]='b' → length=0
  expand(2,3): s[2]='b' ≠ s[3]='a' → length=0
  expand(3,4): s[3]='a' ≠ s[4]='d' → length=0

Best overall = "bab"  ✓  (or "aba" if we found it first — both are valid)
"""


def longest_palindrome(s: str) -> str:
    def expand(left: int, right: int) -> str:
        """
        Expand outward from center (left, right) while characters match.
        Works for both odd-length (left==right) and even-length (right==left+1).

        After the loop: left and right are ONE STEP too far (mismatch/out-of-bounds).
        So the actual palindrome is s[left+1 : right] — note left+1 and NOT right+1!
        """
        while left >= 0 and right < len(s) and s[left] == s[right]:
            left  -= 1   # expand left boundary outward
            right += 1   # expand right boundary outward
        # Loop exits when s[left] != s[right] or boundary hit
        # The last VALID palindrome was one step before: s[left+1 .. right-1]
        # In Python slicing: s[left+1 : right]  (right is exclusive)
        return s[left + 1 : right]

    result = ""

    for i in range(len(s)):
        # Try BOTH odd and even centers at each position i
        odd  = expand(i, i)       # Palindrome centered AT character i (odd length)
        even = expand(i, i + 1)   # Palindrome centered BETWEEN i and i+1 (even length)

        # Keep whichever is longer
        if len(odd)  > len(result): result = odd
        if len(even) > len(result): result = even

    return result


# ── Tests ──────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    # Multiple valid answers — check membership
    res = longest_palindrome("babad")
    assert res in ("bab", "aba"), f"Got {res}"

    assert longest_palindrome("cbbd") == "bb"      # even palindrome
    assert longest_palindrome("a")    == "a"        # single char
    assert longest_palindrome("racecar") == "racecar"  # full string
    assert longest_palindrome("abba") == "abba"     # even-length full palindrome
    assert longest_palindrome("ac")   in ("a", "c") # no 2-char palindrome
    assert longest_palindrome("bb")   == "bb"       # 2-char palindrome
    assert longest_palindrome("aacabdkacaa") == "aca"  # substring

    print("All tests passed!")
