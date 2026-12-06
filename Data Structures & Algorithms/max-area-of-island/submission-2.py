class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        if not grid:
            return 0

        row = len(grid)
        col = len(grid[0])
        vis = [[False] * col for _ in range(row)]
        maxArea = 0

        for i in range(row):
            for j in range(col):
                if grid[i][j] == 1 and not vis[i][j]:
                    area = self.helper(grid, i, j, vis)
                    maxArea = max(maxArea, area)
        return maxArea
    
    def helper(self, grid, r, c, vis):
        q = deque()
        q.append((r, c))
        vis[r][c] = True
        area = 0

        dr = [-1, 0, 1, 0]
        dc = [0, 1, 0, -1]

        while q:
            curr = q.popleft()
            area += 1
            currr = curr[0]
            currc = curr[1]
            for k in range(4):
                nr = currr + dr[k]
                nc = currc + dc[k]
                if nr >= 0 and nc >= 0 and nr < len(grid) and nc < len(grid[0]) and grid[nr][nc] == 1 and not vis[nr][nc]:
                    vis[nr][nc] = True
                    q.append((nr, nc))

        return area

                    