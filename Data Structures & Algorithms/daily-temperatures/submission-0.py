class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        ans = [0] * len(temperatures)
        stack = []
        for j in range(len(temperatures)):
            i = temperatures[j]
            if stack == []:
                stack.append([i, j])
                continue
            if stack[-1][0] >= i:
                stack.append([i, j])
            else:
                while True:
                    if stack == []:
                        break
                    if stack[-1][0] < i:
                        t, x = stack.pop()
                        ans[x] = j - x 
                    else:
                        break
                stack.append([i,j])
        return ans