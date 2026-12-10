# ==========================================================
# 1752. Check if Array Is Sorted and Rotated
# Difficulty : Easy
# Language   : Python
# Solution   : #1
# Runtime    : 0 ms (Beats 100%)
# Memory     : 12.2 MB (Beats 59%)
# Link       : https://leetcode.com/problems/check-if-array-is-sorted-and-rotated/
# ==========================================================

class Solution(object):
    def check(self, nums):
        count = 0
        n = len(nums)
        for i in range(0,n-1):
            if nums[i] > nums[i+1]:
                count = count + 1
        if nums[n-1] > nums[0]:
            count = count + 1
        if count > 1:
            return False
        return True
        