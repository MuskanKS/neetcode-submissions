class Custom:
    pacific = False
    atlantic = False
    def __init__(self, pacific, atlantic):
        self.pacific = pacific
        self.atlantic = atlantic

class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        n = len(heights)
        m = len(heights[0])
        res = []

        cells = [[Custom(False, False) for j in range(m)] for i in range(n)]

        pacificQ = deque()
        atlanticQ = deque()

        for i in range(n):
            for j in range(m):
                if i == 0 or j == 0:
                    cells[i][j].pacific = True
                    pacificQ.append((i, j))
                if i == n - 1 or j == m - 1:
                    cells[i][j].atlantic = True
                    atlanticQ.append((i, j))
        isPacific = True
        isAtlantic = False
        self.helper(heights, pacificQ, n, m, cells, isPacific, isAtlantic)

        isPacific = False
        isAtlantic = True
        self.helper(heights, atlanticQ, n, m, cells, isPacific, isAtlantic)

        for i in range(n):
            for j in range(m):
                if cells[i][j].pacific and cells[i][j].atlantic:
                    res.append((i, j))

        return res

    def helper(self, heights, queue, n, m, cells, isPacific, isAtlantic):
        dr = [-1, 0, 1, 0]
        dc = [0, -1, 0, 1]

        while queue:
            curr = queue.popleft()
            currr = curr[0]
            currc = curr[1]
            for k in range(4):
                nr = currr + dr[k]
                nc = currc + dc[k]
                if nr < 0 or nc < 0 or nr >= n or nc >= m or heights[nr][nc] < heights[currr][currc]:
                    continue
                if isPacific:
                    if cells[nr][nc].pacific:
                        continue
                    cells[nr][nc].pacific = True
                else:
                    if cells[nr][nc].atlantic:
                        continue
                    cells[nr][nc].atlantic = True
                queue.append((nr, nc))