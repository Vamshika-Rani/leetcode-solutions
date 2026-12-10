# ==========================================================
# 977. Squares of a Sorted Array
# Difficulty : Easy
# Language   : Python
# Solution   : #1
# Runtime    : 13 ms (Beats 53%)
# Memory     : 14.2 MB (Beats 23%)
# Link       : https://leetcode.com/problems/squares-of-a-sorted-array/
# ==========================================================

class Solution(object):
    def sortedSquares(self, nums):
       arr = []
       for i in range(0,len(nums)):
        p = nums[i]*nums[i]
        arr.append(p)
       arr.sort() 
       return arr 
      
        