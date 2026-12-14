class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        R = len(matrix)
        C = len(matrix[0])
        direc = [(0,1), (1,0), (-1,0), (0,-1)]
        def dfs(r,c):
            nonlocal matrix, R, C, direc, memo
            if memo[r][c] != 0:
                return memo[r][c]
            best = 1
            for x,y in direc:
                nr = r + x
                nc = c + y
                if 0 <= nr < R and 0 <= nc < C:
                    if matrix[nr][nc] > matrix[r][c]:
                        best = max(best, 1 + dfs(nr,nc))
            memo[r][c] = best
            return best
        memo = [[0]*C for i in range(R)]
        ans = 0
        for i in range(R):
            for j in range(C):
                ans = max(ans, dfs(i,j))
        return ans









