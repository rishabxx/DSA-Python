"""
Problem 14: Merge Intervals
Difficulty: Medium
Topic: Arrays, Sorting
LeetCode: #56

Problem Statement:
    Given an array of intervals, merge all overlapping ones.

Example:
    Input:  [[1,3],[2,6],[8,10],[15,18]]
    Output: [[1,6],[8,10],[15,18]]

Approach:
    1. Sort by start time
    2. Greedily merge current interval with the last merged if overlapping
    Time:  O(n log n)  due to sorting
    Space: O(n)
"""

def merge(intervals: list[list[int]]) -> list[list[int]]:
    intervals.sort(key=lambda x: x[0])
    merged = [intervals[0]]

    for start, end in intervals[1:]:
        if start <= merged[-1][1]:           # Overlapping
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])

    return merged


if __name__ == "__main__":
    assert merge([[1,3],[2,6],[8,10],[15,18]]) == [[1,6],[8,10],[15,18]]
    assert merge([[1,4],[4,5]])               == [[1,5]]
    assert merge([[1,4],[0,4]])               == [[0,4]]
    assert merge([[1,4],[2,3]])               == [[1,4]]
    print("✅ All tests passed!")
