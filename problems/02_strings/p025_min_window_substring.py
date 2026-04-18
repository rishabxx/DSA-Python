"""
Problem 25: Minimum Window Substring
Difficulty: Hard
Topic: Strings, Sliding Window, Two Hashmaps
LeetCode: #76

═══════════════════════════════════════════════════════════════
PROBLEM STATEMENT
═══════════════════════════════════════════════════════════════
Given two strings s and t, return the MINIMUM LENGTH WINDOW
(substring of s) that contains ALL characters of t (including
duplicates). Return "" if no such window exists.

Constraints:
  - 1 <= s.length, t.length <= 100,000
  - Characters can repeat in t → frequency must match!

Examples:
  s="ADOBECODEBANC", t="ABC"  → "BANC"  (length 4)
  s="a", t="a"                → "a"     (exact match)
  s="a", t="aa"               → ""      (can't satisfy, only one 'a')

═══════════════════════════════════════════════════════════════
APPROACH: Variable Sliding Window with "have / required" counters
═══════════════════════════════════════════════════════════════

Key challenge:  t may have duplicates (t="AAB" needs at least 2 A's).
Key insight: Track TWO counts:
  `need`     = how many of each character t requires (from Counter(t))
  `have`     = how many DISTINCT characters in the window are FULLY satisfied
  `required` = len(need) = how many distinct chars we need to satisfy

A character c is "fully satisfied" in our window when:
  window_freq[c] == need[c]
  (exactly the required count — more is fine since we track separately)

When have == required:
  → All characters of t are covered → we have a valid window!
  → Record the window, then try to SHRINK from the left to minimize length.
  → Shrink until we lose a needed character (have drops below required).

Time: O(|s| + |t|)  — each character is added and removed at most once.
Space: O(|t|)       — for the two frequency maps (bounded by unique chars in t).

═══════════════════════════════════════════════════════════════
VISUAL TRACE — s="ADOBECODEBANC", t="ABC"
═══════════════════════════════════════════════════════════════

need = {A:1, B:1, C:1}   required=3   (3 distinct characters to satisfy)

EXPAND phase (right pointer scans right):
r=0  ch='A': freq={A:1},  freq[A]==need[A] → have=1
r=1  ch='D': freq={A:1,D:1},  'D' not in need
r=2  ch='O': freq+O, not in need
r=3  ch='B': freq={..B:1}, freq[B]==need[B]=1 → have=2
r=4  ch='E': not in need
r=5  ch='C': freq={..C:1}, freq[C]==need[C]=1 → have=3 == required!

→ Window "ADOBEC" [0..5] is VALID. Record it (length=6).

SHRINK phase (left pointer moves right while window remains valid):
  Remove s[0]='A': freq[A]=0 < need[A]=1 → have=2 < required → STOP shrinking
  → Can't shrink further without losing validity.
  → Record "ADOBEC" as best so far. Advance left to 1.

EXPAND again from r=6 ch='O': not in need
r=7 ch='D': not in need
r=8 ch='E': not in need
r=9 ch='B': freq[B]=2 (not 1 → freq already satisfied, no change to have)
r=10 ch='A': freq[A]=1==need[A] → have=3 again!

→ Window "DOBECODEBA" [1..10] is VALID. Record (length=10) NOT better than "ADOBEC".

SHRINK from left=1:
  Remove 'D': not in need, no change to have. left=2.
  Remove 'O': not in need. left=3.
  Remove 'B': freq[B]=1>=need[B]=1 → still satisfied. left=4.
  Remove 'E': not in need. left=5.
  Remove 'C': freq[C]=0 < need[C]=1 → have drops to 2 → STOP!
  → Best window from this contraction: s[5..10]="CODEBA"... let me check.
    Actually the last valid window before losing was left=5: "CODEBA" [5..10], length=6.
    Not better. Advance left to 6.

Continue EXPAND:
r=11 ch='N': not in need
r=12 ch='C': freq[C] back to 1 == need[C] → have=3!

→ Window s[6..12]="ODEBANC" is VALID. Length=7, NOT better.

SHRINK from left=6:
  Remove 'O': not in need. left=7.
  Rem 'D': left=8. Rem 'E': left=9. Rem 'B': freq[B]>=1 still. left=10.
  Remove 'A': freq[A]=0 < need[A] → have drops → STOP!
  last valid: left=10: s[10..12]="ANC"... hmm wait, we need B.
  Actually: before removing A, the window was s[9..12]="BANC" (length=4). ← BEST!

Wait let me recount: after removing B at left=9, the remaining is [10..12]="ANC".
ANC doesn't have B... so we stopped when we removed A from [10..12]:
  s[9..12]="BANC" had B, A, N, C — but where's the B contribution?
  freq from our shrink: freq[B] was 1 when left=9. After removing B: freq[B]=0 < 1 → stop!
  So s[9..12]="BANC" is the VALID window at that point. Length=4 ← NEW BEST!

Final answer: "BANC"  ✓
"""

from collections import Counter

def min_window(s: str, t: str) -> str:
    if not t or not s:
        return ""

    # need: how many of each character in t we must have in our window
    need = Counter(t)
    # required: number of DISTINCT characters we need to fully satisfy
    required = len(need)

    # have: how many distinct characters in our window currently meet their required count
    have = 0
    # freq: current character frequencies in our sliding window [left..right]
    freq: dict[str, int] = {}

    # Best window tracking: (length, left_index, right_index)
    best_len = float('inf')
    best_l = best_r = 0

    left = 0

    for right, ch in enumerate(s):
        # EXPAND: add s[right] to the window
        freq[ch] = freq.get(ch, 0) + 1

        # Check if adding ch just SATISFIED its required count
        # (we only count it if freq[ch] exactly reaches need[ch] — going over doesn't re-trigger)
        if ch in need and freq[ch] == need[ch]:
            have += 1

        # SHRINK: while our window is valid (all characters of t are covered),
        # try to find a smaller valid window by moving left forward
        while have == required:
            # Record this valid window if it's the best (smallest) we've seen
            window_len = right - left + 1
            if window_len < best_len:
                best_len = window_len
                best_l, best_r = left, right

            # Remove s[left] from the window (shrink from left)
            left_ch = s[left]
            freq[left_ch] -= 1

            # If removing left_ch causes its count to drop BELOW what's needed,
            # our window is no longer valid → have decreases
            if left_ch in need and freq[left_ch] < need[left_ch]:
                have -= 1

            left += 1   # advance left boundary

    # Return the best window found, or "" if no valid window exists
    return s[best_l:best_r + 1] if best_len != float('inf') else ""


# ── Tests ──────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    # Standard cases
    assert min_window("ADOBECODEBANC", "ABC") == "BANC"
    assert min_window("a", "a") == "a"

    # Cannot satisfy (t has more of a char than s)
    assert min_window("a", "aa") == ""

    # t with duplicate characters
    assert min_window("aa", "aa") == "aa"

    # s and t are equal
    assert min_window("abc", "abc") == "abc"

    # t requires a character not in s
    assert min_window("abc", "d") == ""

    # Entire string is the minimum window
    assert min_window("cabwefgewcwaefgcf", "cae") == "cwae"

    print("✅ All tests passed!")
