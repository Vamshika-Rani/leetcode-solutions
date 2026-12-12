# ==========================================================
# 349. Intersection of Two Arrays
# Difficulty : Easy
# Language   : Python
# Solution   : #2
# Runtime    : 17 ms (Beats 23%)
# Memory     : 12.2 MB (Beats 86%)
# Link       : https://leetcode.com/problems/intersection-of-two-arrays/
# ==========================================================

class Solution(object):
    def intersection(self, nums1, nums2):
        result = []
        for i in nums1:
            if i in nums2 and i not in result:
                result.append(i)
        return result
