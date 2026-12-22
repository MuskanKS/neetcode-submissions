class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        fresh = 0
        row = len(grid)
        col = len(grid[0])

        q = deque()
        for i in range(row):
            for j in range(col):
                if grid[i][j] == 1:     #if fresh increase fresh count
                    fresh += 1
                elif grid[i][j] == 2:
                    q.append((i, j))
                else:
                    continue

        dr = [-1, 0, 1, 0]
        dc = [0, -1, 0, 1]
        time = 0

        while q and fresh:
            size = len(q)
            print(size)
            for _ in range(size):
                curr = q.popleft()
                currr = curr[0]
                currc = curr[1]
                for k in range(4):
                    nr = currr + dr[k]
                    nc = currc + dc[k]
                    if nr >= 0 and nc >= 0 and nr < row and nc < col and grid[nr][nc] == 1:
                        q.append((nr, nc))
                        grid[nr][nc] = 2
                        fresh -= 1
            time += 1

    
        return time if fresh == 0 else -1
