# ==========================================================
# 66. Plus One
# Difficulty : Easy
# Language   : Python
# Solution   : #2
# Runtime    : 0 ms (Beats 100%)
# Memory     : 12.1 MB (Beats 80%)
# Link       : https://leetcode.com/problems/plus-one/
# ==========================================================

class Solution(object):
    def plusOne(self, digits):
        n = len(digits)
        for i in range (n-1,-1,-1):
            if digits[i] <= 8:
                digits[i] = (digits[i] + 1)
                return digits
            if digits[i] == 9:
                digits[i] = 0

        digits.insert(0,1)
        return digits

        

              



        

                