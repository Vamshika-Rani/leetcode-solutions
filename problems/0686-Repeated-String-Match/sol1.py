# ==========================================================
# 686. Repeated String Match
# Difficulty : Medium
# Language   : Python
# Solution   : #1
# Runtime    : 71 ms (Beats 88%)
# Memory     : 12.1 MB (Beats 85%)
# Link       : https://leetcode.com/problems/repeated-string-match/
# ==========================================================

class Solution(object):
    def repeatedStringMatch(self, a, b):
        count = (len(b) + len(a) - 1) // len(a)
        
        if b in a * count:
            return count
        if b in a * (count + 1):
            return count + 1
        return -1
        
        