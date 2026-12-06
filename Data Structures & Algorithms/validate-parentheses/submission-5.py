class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        parenthese ={'(':')','{':'}','[':']'}

        for x in s:
            if x not in parenthese:
                if not stack or parenthese[stack.pop()] != x:
                    return False
            else:
                stack.append(x)
        return len(stack) == 0
            
        