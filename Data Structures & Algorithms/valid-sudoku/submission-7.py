class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(9):
            if not self.helperrow(board, i):
                return False
        
        for j in range(9):
            if not self.helpercol(board, j):
                return False

        for i in range(0, 9, 3):
            for j in range(0, 9, 3):
                if not self.helpercolrow(board, i, j):
                    return False
        
        return True

    def helperrow(self, board, row):
        hs = set()

        for col in range(9):
            if board[row][col] == ".":
                continue
            elif board[row][col] in hs:
                return False
            else:
                hs.add(board[row][col])

        return True

    def helpercol(self, board, col):
        hs = set()
        for row in range(9):
            if board[row][col] == ".":
                continue
            elif board[row][col] in hs:
                return False
            else:
                hs.add(board[row][col])

        return True

    def helpercolrow(self, board, row, col):
        hs = set()
        for r in range(row, row + 3):
            for c in range(col, col + 3):
                if board[r][c] == ".":
                    continue
                elif board[r][c] in hs:
                    return False
                else:
                    hs.add(board[r][c])

        return True