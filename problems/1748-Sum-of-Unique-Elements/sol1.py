# ==========================================================
# 1748. Sum of Unique Elements
# Difficulty : Easy
# Language   : Python
# Solution   : #1
# Runtime    : 0 ms (Beats 100%)
# Memory     : 12.2 MB (Beats 46%)
# Link       : https://leetcode.com/problems/sum-of-unique-elements/
# ==========================================================

class Solution(object):
    def sumOfUnique(self, nums):
        sum = 0
        freq = {}
        for i in nums:
            if i in freq:
                freq[i] = freq[i] + 1
            else:
                freq[i] = 1

        for i in freq:
            if freq[i] == 1:
                sum = sum + i

        return sum 