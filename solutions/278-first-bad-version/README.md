# 278. First Bad Version

[Problem](https://leetcode.com/problems/first-bad-version/) · Easy · Binary Search

## Approach

Versions go from good to bad exactly once, so binary search for the switch.
If `mid` is bad, the answer is `mid` or earlier. If it is good, the answer is after `mid`.

## Complexity

- Time: O(log n)
- Space: O(1)
