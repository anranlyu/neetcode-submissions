class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        
        seen = {}
        def dfs(i,j,l):
            if i>=len(text1) or j >= len(text2):
                return l
            if (i,j,l) in seen:
                return seen[(i,j,l)]
            if text1[i]==text2[j]:
                seen[(i,j,l)]=dfs(i+1,j+1,l+1)
                return seen[(i,j,l)]
            else:
                seen[(i,j,l)] = max(dfs(i+1,j,l),dfs(i,j+1,l))
                return seen[(i,j,l)]
        return dfs(0,0,0)