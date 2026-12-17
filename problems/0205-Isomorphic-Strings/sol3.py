# ==========================================================
# 205. Isomorphic Strings
# Difficulty : Easy
# Language   : Python
# Solution   : #3
# Runtime    : 11 ms (Beats 63%)
# Memory     : 13.4 MB (Beats 74%)
# Link       : https://leetcode.com/problems/isomorphic-strings/
# ==========================================================

class Solution(object):
    def isIsomorphic(self, s, t):
        if len(s) != len(t):
            return false
        
        map1 = {}
        map2 = {}

        for i in range(len(s)):
            a = s[i]
            b = t[i]

            if a in map1:
                if map1[a] != b:
                    return False

            if b in map2:
                if map2[b] != a:
                    return False

            map1[a] = b
            map2[b] = a

        return True


