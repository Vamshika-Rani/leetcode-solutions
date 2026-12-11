# ==========================================================
# 605. Can Place Flowers
# Difficulty : Easy
# Language   : Python
# Solution   : #1
# Runtime    : 9 ms (Beats 74%)
# Memory     : 12.8 MB (Beats 54%)
# Link       : https://leetcode.com/problems/can-place-flowers/
# ==========================================================

class Solution(object):
    def canPlaceFlowers(self, flowerbed, n):
        count = 0
        for i in range(0,len(flowerbed)):
            if flowerbed[i] == 0 and (i == 0 or flowerbed[i-1] == 0) and (i == len(flowerbed)-1 or flowerbed[i+1] == 0):
                flowerbed[i] = 1
                count = count + 1
        
        if count >= n:
            return True

        return False
        