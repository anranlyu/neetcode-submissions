class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:

        seen = {}
        def dfs(i,total):
            if (i,total) in seen:
                return seen[(i,total)]
            if i == len(nums):
                seen[(i,total)] = target == total
                return seen[(i,total)]
            if i > len(nums):
                return 0
            seen[(i,total)] = dfs(i+1,total+nums[i]) + dfs(i+1,total-nums[i])
            return seen[(i,total)]

        return dfs(0,0)