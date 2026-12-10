# ==========================================================
# 905. Sort Array By Parity
# Difficulty : Easy
# Language   : Python
# Solution   : #1
# Runtime    : 5 ms (Beats 19%)
# Memory     : 12.9 MB (Beats 57%)
# Link       : https://leetcode.com/problems/sort-array-by-parity/
# ==========================================================

class Solution(object):
    def sortArrayByParity(self, nums):
        arr = []
        for i in range(len(nums)-1,-1,-1):
            if nums[i] % 2 == 0:
                arr.append(nums[i])
                nums.pop(i)

        return arr + nums
        