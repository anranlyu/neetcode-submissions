class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left , right = 0 , 1
        length = 1 if len(s) else 0

        while right < len(s):
            if s[right] in  s[left:right]:
                left+=1
            else:
                length = max(length,right-left+1)
                right+=1
        
        return length 


