# ==========================================================
# 383. Ransom Note
# Difficulty : Easy
# Language   : Python
# Solution   : #1
# Runtime    : 313 ms (Beats 6%)
# Memory     : 14.9 MB (Beats 5%)
# Link       : https://leetcode.com/problems/ransom-note/
# ==========================================================

class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        magazine = list(magazine) 
        for i in range(len(ransomNote)):
            if ransomNote[i] in magazine:
                magazine.remove(ransomNote[i])
            else:
                return False
        return True

        