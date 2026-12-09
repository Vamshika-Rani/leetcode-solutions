# ==========================================================
# 219. Contains Duplicate II
# Difficulty : Easy
# Language   : Python
# Solution   : #1
# Runtime    : 73 ms (Beats 39%)
# Memory     : 29.6 MB (Beats 15%)
# Link       : https://leetcode.com/problems/contains-duplicate-ii/
# ==========================================================

class Solution(object):
    def containsNearbyDuplicate(self, nums, k):
        seen = {}
        for i in range(len(nums)):
            if nums[i] in seen:
                if i - seen[nums[i]] <= k:
                    return True
            seen[nums[i]] = i
        return False
        