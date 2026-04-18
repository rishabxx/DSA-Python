"""
Problem 27: Encode and Decode Strings
Difficulty: Medium
Topic: Strings, Design
LeetCode: #271 (premium) / NeetCode

Problem Statement:
    Design an algorithm to encode a list of strings to one string
    and decode it back to the original list.

Approach: Length-prefix encoding
    Format: "<length>#<string>"
    Example: ["hello","world"] → "5#hello5#world"
    This handles any characters including '#'.

    Time:  O(n) encode/decode
    Space: O(n)
"""

def encode(strs: list[str]) -> str:
    return "".join(f"{len(s)}#{s}" for s in strs)


def decode(s: str) -> list[str]:
    result = []
    i = 0
    while i < len(s):
        j = s.index('#', i)
        length = int(s[i:j])
        result.append(s[j + 1: j + 1 + length])
        i = j + 1 + length
    return result


if __name__ == "__main__":
    tests = [
        ["hello", "world"],
        ["", ""],
        ["#", "##"],
        ["lint", "code", "love", "you"],
    ]
    for strs in tests:
        assert decode(encode(strs)) == strs, f"Failed for {strs}"
    print("✅ All tests passed!")
