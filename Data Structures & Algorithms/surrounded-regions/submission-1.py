class Solution:
    def solve(self, board: List[List[str]]) -> None:
        if not board:
            return

        row = len(board)
        col = len(board[0])
        q = deque()

        for i in range(row):
            for j in range(col):
                if i == 0 or j == 0 or i == row - 1 or j == col - 1:
                    if board[i][j] == "O":
                        board[i][j] = "T"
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
                if nr >= 0 and nc >= 0 and nr < row and nc < col and board[nr][nc] == "O":
                    board[nr][nc] = "T"
                    q.append((nr, nc))

        for i in range(row):
            for j in range(col):
                if board[i][j] == "O":
                    board[i][j] = "X"
                elif board[i][j] == "T":
                    board[i][j] = "O"

        


