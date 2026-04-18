# 🔤 Strings — Complete Theory Guide

---

## 1. Strings in Python — Foundation

A string is an **immutable sequence of Unicode characters**. This single fact
drives almost every important decision in string algorithm design.

```
String memory model:
  s = "hello"
  ┌─────────────────────────────────────────┐
  │  h    e    l    l    o                  │
  │  0    1    2    3    4   ← positive idx │
  │ -5   -4   -3   -2   -1  ← negative idx │
  └─────────────────────────────────────────┘
  len(s) = 5

IMMUTABLE means:
  s[0] = 'H'   # ← TypeError! Can't modify in-place
  s = 'H' + s[1:]  # Creates an ENTIRELY NEW string (O(n))

Why does immutability matter for performance?
  Building a string with concatenation in a loop:
    result = ""
    for ch in chars:
        result += ch   # O(n) each time → O(n²) total!

  The RIGHT way: collect in a list, then join:
    result = ''.join(chars)   # O(n) total ✓
```

---

## 2. Complexity Reference

| Operation                   | Time        | Note                                      |
|-----------------------------|-------------|-------------------------------------------|
| `s[i]` access               | O(1)        | Direct index                              |
| `s[l:r]` slice              | O(r-l)      | Creates a new string                      |
| `s + t` concatenation       | O(n+m)      | Use `''.join(list)` in loops              |
| `len(s)`                    | O(1)        | Stored as metadata                        |
| `ch in s` search            | O(n)        | Linear scan                               |
| `s.find(t)` naive search    | O(n·m)      | Use KMP for repeated pattern searches     |
| `Counter(s)` frequency map  | O(n)        | Builds a dict of character counts         |
| `sorted(s)`                 | O(n log n)  | Returns a list of sorted characters       |

---

## 3. Python String Arsenal (DSA Cheatsheet)

```python
# Character ↔ integer (essential for freq arrays)
ord('a')   # → 97   ord('A') → 65   ord('0') → 48
chr(97)    # → 'a'

# Frequency counting (most common DSA need)
from collections import Counter
Counter("hello")         # → Counter({'l': 2, 'h': 1, 'e': 1, 'o': 1})
Counter("aab") == Counter("aba")  # True → anagram check!

# Type checks (palindrome, alphanumeric problems)
'a'.isalpha()    # True    'A'.isalpha()  → True   '1'.isalpha() → False
'3'.isdigit()    # True
'a3'.isalnum()   # True    ' '.isalnum()  → False

# Case-insensitive comparison
'A'.lower() == 'a'.lower()   # True

# Splitting and joining (very common with word problems)
"hello world".split()           # ['hello', 'world']
"a,b,,c".split(',')             # ['a', 'b', '', 'c']
" ".join(["a", "b", "c"])       # "a b c"
"".join(['h','e','l','l','o'])  # "hello"  O(n)

# Reversing (two-pointer problems)
s[::-1]           # new reversed string — O(n)
list(s)[::-1]     # as a list, then reverse

# String formatting (sometimes needed for digit problems)
str(123)    # "123"
int("123")  # 123
```

---

## 4. Core Patterns (Deep Dives)

### 4.1 Frequency Map / Anagram Detection

*"Two strings are anagrams if and only if they have identical character frequencies."*

```
Is "anagram" an anagram of "nagaram"?

Method 1: Sort both and compare
  sorted("anagram") = "aaagmnr"
  sorted("nagaram") = "aaagmnr"
  Equal → True ✓   (O(n log n) but simple)

Method 2: Count with a 26-element array (O(n)):
  For each char in s1: freq[ch - 'a']++
  For each char in s2: freq[ch - 'a']--
  If all elements are 0 → anagram!

  "anagram":  a=3, g=1, m=1, n=1, r=1
  Subtract "nagaram": a-3=0, g-1=0, m-1=0, n-1=0, r-1=0  → ALL ZEROS ✓

Counter method (cleanest for Python):
  Counter("anagram") == Counter("nagaram")   → True
```

```python
def is_anagram(s: str, t: str) -> bool:
    # O(n) time, O(1) space (alphabet size is constant)
    if len(s) != len(t):
        return False

    count = [0] * 26  # one slot per lowercase letter

    for cs, ct in zip(s, t):
        count[ord(cs) - ord('a')] += 1   # add for s
        count[ord(ct) - ord('a')] -= 1   # subtract for t

    return all(x == 0 for x in count)   # anagram iff all zero

# Alternative: group anagrams
def group_anagrams(strs: list[str]) -> list[list[str]]:
    from collections import defaultdict
    groups = defaultdict(list)
    for s in strs:
        # Canonical key = sorted characters (anagrams share the same sorted form)
        key = tuple(sorted(s))
        groups[key].append(s)
    return list(groups.values())
```

---

### 4.2 Palindrome — Two Pointer Check

*"A palindrome reads the same forwards and backwards. Contract from both ends."*

```
"A man, a plan, a canal: Panama"

After normalizing (only alphanumeric, lowercase):
  "amanaplanacanalpanama"

Two pointer check:
  l=0 'a'  r=20 'a'  → match ✓ → l++, r--
  l=1 'm'  r=19 'm'  → match ✓ → l++, r--
  l=2 'a'  r=18 'a'  → match ✓ → ...
  All match! → True ✓

For LONGEST palindromic SUBSTRING: expand around center.
  For each position i, try expanding:
    Odd length: center at i      → expand(i, i)
    Even length: center between  → expand(i, i+1)

"racecar":
  Centers: r a c [e] c a r
  Expand from 'e' (idx 3): e→c-c→a-a→r-r → "racecar" ✓ (length 7)
  This is the longest → answer = "racecar"
```

```python
# Valid Palindrome (LeetCode #125)
def is_palindrome(s: str) -> bool:
    l, r = 0, len(s) - 1
    while l < r:
        while l < r and not s[l].isalnum():   # skip non-alphanumeric
            l += 1
        while l < r and not s[r].isalnum():
            r -= 1
        if s[l].lower() != s[r].lower():     # case-insensitive comparison
            return False
        l += 1
        r -= 1
    return True

# Longest Palindromic Substring (LeetCode #5)
def longest_palindrome(s: str) -> str:
    result = ""

    def expand(l: int, r: int) -> str:
        """Expand outward from center (l, r) while chars match."""
        while l >= 0 and r < len(s) and s[l] == s[r]:
            l -= 1
            r += 1
        return s[l+1:r]   # l+1, r because we went ONE step too far

    for i in range(len(s)):
        odd  = expand(i, i)        # odd-length palindromes (single center)
        even = expand(i, i+1)      # even-length palindromes (center between i and i+1)
        result = max(result, odd, even, key=len)

    return result
```

---

### 4.3 Variable Sliding Window (Longest Substring)

*"Expand right; when violated, shrink from left."*

```
s = "a b c a b c b b"
     0 1 2 3 4 5 6 7

Window = set of chars in [left..right].
char_index = {char → last seen index}

right=0: ch='a', no dup. window=[0..0]="a", size=1
right=1: ch='b', no dup. window=[0..1]="ab", size=2
right=2: ch='c', no dup. window=[0..2]="abc", size=3
right=3: ch='a', SEEN at 0. left=max(0, 0+1)=1. window=[1..3]="bca", size=3
right=4: ch='b', SEEN at 1. left=max(1, 1+1)=2. window=[2..4]="cab", size=3
right=5: ch='c', SEEN at 2. left=max(2, 2+1)=3. window=[3..5]="abc", size=3
right=6: ch='b', SEEN at 4. left=max(3, 4+1)=5. window=[5..6]="cb",  size=2
right=7: ch='b', SEEN at 6. left=max(5, 6+1)=7. window=[7..7]="b",   size=1

Answer = 3  ✓

Critical bug: left = max(left, last_seen[ch] + 1)
The max() prevents left from moving BACKWARD when a character was seen
before the current window started.
```

---

### 4.4 Fixed-Size Sliding Window (All Anagrams)

*"Window of fixed size k; maintain a frequency count; compare to target."*

```
s = "cbaebabacd"   p = "abc"   window_size = 3

need = Counter("abc") = {a:1, b:1, c:1}
Use `matches` counter: how many characters currently match their needed count.

Start: window "cba"   window_freq = {c:1, b:1, a:1}
  All 3 chars match their count → matches = 3 == len(need) → anagram found at i=0!

Slide: add 'e' (i=3), remove 'c' (i=0):
  Remove c: window_freq[c] goes to 0 ≠ need[c]=1 → matches-- → matches=2
  Add e:    'e' not in need → no change
  matches=2 ≠ 3

Continue sliding...
  At i=6: window "bac" → {b:1, a:1, c:1} → all match → anagram at i=4!

Result: [0, 4]  ✓
```

```python
from collections import Counter

def find_anagrams(s: str, p: str) -> list[int]:
    need = Counter(p)
    window = Counter(s[:len(p)])  # initial window
    result = []
    matches = sum(1 for ch in need if window[ch] == need[ch])

    if matches == len(need):
        result.append(0)

    for i in range(len(p), len(s)):
        # Add new character on the right
        right_ch = s[i]
        if right_ch in need:
            if window[right_ch] == need[right_ch]:
                matches -= 1    # was matching, about to overshoot
            window[right_ch] += 1
            if window[right_ch] == need[right_ch]:
                matches += 1    # now matches again

        # Remove character leaving on the left
        left_ch = s[i - len(p)]
        if left_ch in need:
            if window[left_ch] == need[left_ch]:
                matches -= 1    # was matching, about to go under
            window[left_ch] -= 1
            if window[left_ch] == need[left_ch]:
                matches += 1    # deficit cleared

        if matches == len(need):
            result.append(i - len(p) + 1)

    return result
```

---

### 4.5 Expand Around Center (Longest Palindrome)

*"For a string of length n, there are 2n-1 possible centers. Try all."*

```
Odd palindromes: center at character i
  "racecar": center at e(3) → "racecar" (full string)

Even palindromes: center BETWEEN characters i and i+1
  "abba": center between b(1) and b(2) → "abba" (full string)
                         ↑ ↑
                   i=1   i+1=2

Both odd and even:  must try BOTH for every position!
  Overlook even → miss palindromes like "abba", "cbbc"
```

---

### 4.6 KMP — Pattern Search in O(n+m)

*"Build a failure function so mismatches don't force full restart"*

```
Pattern: "ABABC"
Text:    "ABABABABC"

Failure (lps) array: [0, 0, 1, 2, 0]
  lps[i] = length of longest proper prefix of pattern[0..i] that is also a suffix

Why it helps:
  After matching "ABAB" then seeing a mismatch at 'C' (expected) vs 'A' (actual),
  instead of restarting from 0, we jump to lps[3]=2.
  This means we already know "AB" is matched — skip those!

  Text:    A B A B A B A B C
  Pattern: A B A B C
                ↑ mismatch at i=4 (C ≠ A)
  Jump:    lps[3]=2 → restart pattern from index 2
  Pattern:     A B A B C
                   ↑ continue from here
  Eventually match!
```

```python
def kmp_search(text: str, pattern: str) -> list[int]:
    def build_lps(p: str) -> list[int]:
        """Build failure function: lps[i] = longest proper prefix-suffix length."""
        lps = [0] * len(p)
        length = 0   # length of current longest proper prefix-suffix
        i = 1
        while i < len(p):
            if p[i] == p[length]:
                length += 1
                lps[i] = length
                i += 1
            elif length != 0:
                length = lps[length - 1]   # try shorter prefix
            else:
                lps[i] = 0
                i += 1
        return lps

    lps = build_lps(pattern)
    matches = []
    j = 0   # index into pattern

    for i, ch in enumerate(text):
        while j > 0 and ch != pattern[j]:
            j = lps[j-1]        # jump using failure function
        if ch == pattern[j]:
            j += 1
        if j == len(pattern):
            matches.append(i - j + 1)   # full match found
            j = lps[j-1]               # continue looking for more matches

    return matches
```

---

## 5. Length-Prefix Encoding / Decoding

*"Encode a list of strings by prepending each with its length — avoids delimiter conflicts"*

```
Encoding: ["hello", "world", "#test"]
   → "5#hello5#world5##test"
   ↑ format: <length>#<string>

WHY not use a special delimiter like ','?
  If strings contain ',', you'd have ambiguity. Length-prefix is unambiguous.

Decoding: "5#hello5#world5##test"
  Read chars until '#': "5" → length=5
  Read next 5 chars: "hello"
  Read until '#': "5" → length=5
  Read 5: "world"
  Read until '#': "5" → length=5
  Read 5: "#test"  ← '#' inside string is handled perfectly!
```

---

## 6. Pattern Recognition Guide

| Problem says...                            | Think...                              |
|--------------------------------------------|---------------------------------------|
| Anagram / permutation check                | Frequency Counter (Counter)           |
| Is palindrome? (ignore non-alnum)          | Two pointers, contract inward         |
| Longest substring with unique chars        | Variable sliding window + char_index  |
| All anagram positions in s                 | Fixed-size window + frequency compare |
| Longest palindromic substring              | Expand around center (all 2n-1)       |
| Find pattern in text (optimally)           | KMP (build lps then scan)             |
| Group strings that are anagrams            | Counter or sorted tuple as key        |
| Minimum window covering all of t           | Variable window + have/required       |
| Encode/decode arbitrary strings            | Length-prefix encoding                |
| Compare freq over rolling window           | Counter + in/out frequency updates    |

---

## 7. Common Mistakes

```python
# Mistake 1: String concatenation in loops (O(n²))
result = ""
for ch in chars:
    result += ch    # WRONG — O(n) each time!
result = "".join(chars)  # CORRECT — O(n) total

# Mistake 2: Forgetting case insensitivity in palindrome check
s[l] != s[r]              # WRONG for "A man..."
s[l].lower() != s[r].lower()  # CORRECT

# Mistake 3: Left pointer going backward in sliding window
left = last_seen[ch] + 1          # WRONG — may go backward!
left = max(left, last_seen[ch] + 1)  # CORRECT

# Mistake 4: Even palindromes — forgetting to check expand(i, i+1)
# Only expanding from center i catches odd palindromes but misses "abba"!

# Mistake 5: Off-by-one in expand around center
# when loop exits: l and r are ONE STEP PAST the palindrome boundaries
# → return s[l+1 : r]  (NOT s[l:r+1])
while l >= 0 and r < n and s[l] == s[r]:
    l -= 1
    r += 1
return s[l+1:r]  # ← correct extraction
```

---

## 8. Must-Know Problems (Strings)

| #   | Problem                              | Pattern                          | Difficulty |
|-----|--------------------------------------|----------------------------------|-----------|
| 21  | Valid Anagram                        | Frequency counter (26-array)     | Easy      |
| 22  | Valid Palindrome                     | Two pointers with isalnum check  | Easy      |
| 23  | Longest Substring Without Repeating  | Variable sliding window          | Medium    |
| 24  | Longest Repeating Character Replace  | Variable window + max freq trick | Medium    |
| 25  | Minimum Window Substring             | Variable window + have/required  | Hard      |
| 26  | Group Anagrams                       | Sorted key or freq tuple as key  | Medium    |
| 27  | Encode/Decode Strings                | Length-prefix encoding           | Medium    |
| 28  | Longest Palindromic Substring        | Expand around center             | Medium    |
| 29  | Palindromic Substrings (count all)   | Expand around center             | Medium    |
| 33  | Find All Anagrams in String          | Fixed window + match counter     | Medium    |
| 34  | Implement strStr / KMP               | KMP failure function             | Medium    |
