class Solution:
    def uniquePaths(self, m: int, n: int) -> int:

        seen = {}
        
        def dfs(r,c):
            if r>= m or c>= n:
                return 0
            if (r,c) in seen:
                return seen[(r,c)]
            if r==m-1 and c==n-1:
                seen[r,c] = 1
                return 1
            seen[(r+1,c)] = dfs(r+1,c)
            seen[(r,c+1)] =  dfs(r,c+1)
            return seen[(r+1,c)]+seen[(r,c+1)]
        return dfs(0,0)