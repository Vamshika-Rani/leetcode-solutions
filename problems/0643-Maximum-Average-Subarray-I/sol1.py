# ==========================================================
# 643. Maximum Average Subarray I
# Difficulty : Easy
# Language   : Python
# Solution   : #1
# Runtime    : 92 ms (Beats 37%)
# Memory     : 18.9 MB (Beats 52%)
# Link       : https://leetcode.com/problems/maximum-average-subarray-i/
# ==========================================================

class Solution(object):
    def findMaxAverage(self, nums, k):
        n = len(nums)
        window_sum = sum(nums[0:k])
        max_sum = window_sum
        for i in range(k,n):
            window_sum = window_sum - nums[i-k] + nums[i]
            max_sum = max(window_sum, max_sum)

        return max_sum/float(k)
        
        