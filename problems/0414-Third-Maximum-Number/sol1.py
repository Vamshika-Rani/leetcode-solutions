# ==========================================================
# 414. Third Maximum Number
# Difficulty : Easy
# Language   : Python
# Solution   : #1
# Runtime    : 3 ms (Beats 13%)
# Memory     : 13.3 MB (Beats 9%)
# Link       : https://leetcode.com/problems/third-maximum-number/
# ==========================================================

class Solution(object):
    def thirdMax(self, nums):
        nums.sort()
        unique = sorted(set(nums))
        n = len(unique)
        if n<=2:
            return unique[n-1]
        else:
            return unique[n-3]        