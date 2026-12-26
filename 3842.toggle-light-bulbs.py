#
# @lc app=leetcode id=3842 lang=python3
#
# [3842] Toggle Light Bulbs
#

# @lc code=start
class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        res = set()

        for i in bulbs :
            if i in res :
                res.remove(i)
            else :
                res.add(i)
        
        return sorted(list(res))
# @lc code=end

