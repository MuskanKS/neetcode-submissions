class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        if not grid:
            return

        row = len(grid)
        col = len(grid[0])
        INF = 2**31 - 1
        q = deque()

        for i in range(row):
            for j in range(col):
                if grid[i][j] == 0:
                    q.append((i, j))

        dr = [-1, 0, 1, 0]
        dc = [0, -1, 0, 1]

        while q:
            curr = q.popleft()
            currr = curr[0]
            currc = curr[1]
            for k in range(4):
                nr = currr + dr[k]
                nc = currc + dc[k]
                if nr >= 0 and nc >= 0 and nr < row and nc < col and grid[nr][nc] == INF:
                    grid[nr][nc] = grid[currr][currc] + 1
                    q.append((nr, nc))