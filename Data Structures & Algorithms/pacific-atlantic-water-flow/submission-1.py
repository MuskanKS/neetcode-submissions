class Custom:
    pacific = False
    atlantic = False
    def __init__(self, pacific, atlantic):
        self.pacific = pacific
        self.atlantic = atlantic
class Solution:
    dr = [-1, 0, 1, 0]
    dc = [0, -1, 0, 1]

    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        n = len(heights)
        m = len(heights[0])
        cells = [[Custom(False, False) for j in range(m)] for i in range(n)]
        pacificQueue = deque()
        atlanticQueue = deque()
        res = []

        for i in range(n):
            for j in range(m):
                if i == 0 or j == 0:
                    cells[i][j].pacific = True
                    pacificQueue.append((i, j))
                if i == n-1 or j == m-1:
                    cells[i][j].atlantic = True
                    atlanticQueue.append((i, j))
        
        self.bfs(heights, pacificQueue, n, m, cells, True)
        self.bfs(heights, atlanticQueue, n, m, cells, False)

        for i in range(n):
            for j in range(m):
                if cells[i][j].pacific and cells[i][j].atlantic:
                    res.append((i, j))
        
        return res

    def bfs(self, heights, queue, n, m, cells, isPacific):
        while queue:
            size = len(queue)
            for i in range(size):
                cell = queue.popleft()
                row = cell[0]
                col = cell[1]
                for k in range(4):
                    nr = row + self.dr[k]
                    nc = col + self.dc[k]
                    #base case
                    if nr < 0 or nc < 0 or nr >= n or nc >= m or heights[nr][nc] < heights[row][col]:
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
    
