#
# @lc app=leetcode id=1796 lang=python3
#
# [1796] Second Largest Digit in a String
#
# https://leetcode.com/problems/second-largest-digit-in-a-string/

# @lc code=start
class Solution:
    def secondHighest(self, s: str) -> int:
        largest = second = -1

        for ch in s:
            if ch.isdigit():
                d = int(ch)
                if d > largest:
                    second = largest
                    largest = d
                elif second < d < largest:
                    second = d

        return second
# @lc code=end
