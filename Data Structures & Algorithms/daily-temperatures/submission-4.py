class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        output = [0] * n

        stack = []

        for i in range(n):
            while stack:
                if temperatures[i] > temperatures[stack[-1]]:
                    index = stack.pop()
                    output[index]=i-index
                else:
                    break
            stack.append(i)
        return output


        