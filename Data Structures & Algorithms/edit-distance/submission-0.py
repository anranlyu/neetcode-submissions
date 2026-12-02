class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        
        seen = {}
        def dfs(i,j):
            if (i,j) in seen:
                return seen[(i,j)]
            if j == len(word2):
                seen[(i,j)] = len(word1) - i
                return len(word1) - i
            if i == len(word1):
                seen[(i,j)] = len(word2) - j
                return len(word2) - j
            if word1[i] == word2[j]:
                seen[(i,j)] = dfs(i + 1, j + 1)
                return seen[(i,j)]
            else:
                seen[(i,j)] = 1+ min(dfs(i + 1, j),dfs(i, j + 1),dfs(i + 1, j + 1))
                return seen[(i,j)]
        return dfs(0,0)
            
            
