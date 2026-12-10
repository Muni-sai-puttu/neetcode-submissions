class Solution:
    def dailyTemperatures(self, temp: List[int]) -> List[int]:
        ans = [0] * len(temp)
        stack = []
        for i in range(len(temp)):
            curr = temp[i]
            while stack and curr > temp[stack[- 1]]:
                prev = stack.pop()
                ans[prev] = i - prev
            stack.append(i)
        return ans