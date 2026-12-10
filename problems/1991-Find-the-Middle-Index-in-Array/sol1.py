# ==========================================================
# 1991. Find the Middle Index in Array
# Difficulty : Easy
# Language   : Python
# Solution   : #1
# Runtime    : 5 ms (Beats 7%)
# Memory     : 12.3 MB (Beats 7%)
# Link       : https://leetcode.com/problems/find-the-middle-index-in-array/
# ==========================================================

class Solution(object):
    def findMiddleIndex(self, nums):
        n = len(nums)
        for i in range(0,n):
            sum_l = sum(nums[0:i])
            sum_r = sum(nums[i+1:n])
            if sum_l == sum_r:
                return i        
        return -1
        