class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        seen = {}
        def dfs(i,j):
            if (i,j) in seen:
                return seen[(i,j)]
            if i >= len(prices):
                return 0
            if j != -1:
                seen[(i,j)] = max(dfs(i+2,-1) + prices[i] - prices[j], dfs(i+1,j))
                return seen[(i,j)]
            else:
                seen[(i,j)] = max( dfs(i+1,i), dfs(i+1,-1))
                return seen[(i,j)]

        return dfs(0,-1)