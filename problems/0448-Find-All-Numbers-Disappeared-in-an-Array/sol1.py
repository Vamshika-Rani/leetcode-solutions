# ==========================================================
# 448. Find All Numbers Disappeared in an Array
# Difficulty : Easy
# Language   : Python
# Solution   : #1
# Runtime    : 34 ms (Beats 71%)
# Memory     : 26.7 MB (Beats 73%)
# Link       : https://leetcode.com/problems/find-all-numbers-disappeared-in-an-array/
# ==========================================================

class Solution(object):
    def findDisappearedNumbers(self, nums):
        arr = []
        unique = set(nums)
        n = len(unique)
        for i in range (1,len(nums)+1):
            if i not in unique:
                arr.append(i)

        return arr
        