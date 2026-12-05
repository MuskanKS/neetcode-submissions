class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(9):
            if not self.rowhelper(board, i):
                return False
        
        for j in range(9):
            if not self.colhelper(board, j):
                return False
        for i in range(0, 9, 3):
            for j in range(0, 9, 3):
                if not self.rowcolhelper(board, i, j):
                    return False
        return True
        
    def rowhelper(self, board, row):
        hs = set()
        for col in range(9):
            if board[row][col] in hs:
                return False
            elif board[row][col] == ".":
                continue
            hs.add(board[row][col])
        return True

    def colhelper(self, board, col):
        hs = set()
        for row in range(9):
            if board[row][col] == ".":
                continue
            elif board[row][col] in hs:
                return False
            hs.add(board[row][col])

        return True

    def rowcolhelper(self, board, row, col):
        hs = set()
        for r in range(row, row + 3):
            for c in range(col, col + 3):
                if board[r][c] == ".":
                    continue
                elif board[r][c] in hs:
                    return False
                hs.add(board[r][c])
        return True