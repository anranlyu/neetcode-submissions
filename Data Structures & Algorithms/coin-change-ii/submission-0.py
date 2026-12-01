class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        
        seen = {}
        def dfs(i,total):
            if (i,total) in seen:
                return seen[(i,total)]
            if total == amount:
                return 1
            if total > amount:
                return 0
            if i >= len(coins):
                return 0
            seen[(i,total)] = dfs(i,total+coins[i])  + dfs(i+1,total)
            return seen[(i,total)]
        
        return dfs(0,0)

        
