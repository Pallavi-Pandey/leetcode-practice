# 1796. Second Largest Digit in a String

[Problem](https://leetcode.com/problems/second-largest-digit-in-a-string/) · Easy · Hash Table, String

## Approach

Track the two largest distinct digits in one pass, both starting at `-1`.
A digit above `largest` pushes the old `largest` down to `second`.
A digit strictly between the two replaces `second`, so duplicates are ignored.

## Complexity

- Time: O(n)
- Space: O(1)
