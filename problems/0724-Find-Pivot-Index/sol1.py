# ==========================================================
# 724. Find Pivot Index
# Difficulty : Easy
# Language   : Python
# Solution   : #1
# Runtime    : 3675 ms (Beats 5%)
# Memory     : 12.3 MB (Beats 100%)
# Link       : https://leetcode.com/problems/find-pivot-index/
# ==========================================================

class Solution(object):
    def pivotIndex(self, nums):
        n = len(nums)
        for i in range(0,n):
            sum_l = sum(nums[0:i])
            sum_r = sum(nums[i+1:n])
            if sum_l == sum_r:
                return i        
        return -1