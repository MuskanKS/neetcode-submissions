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
                if not self.helperrowcol(board, i, j):
                    return False
        
        return True

        
    def helperrow(self, board, row):
        hs = set()

        for c in range(9):
            if board[row][c] == ".":
                continue
            elif board[row][c] in hs:
                return False
            else:
                hs.add(board[row][c])
        return True


    def helpercol(self, board, col):
        hs = set()
        for r in range(9):
            if board[r][col] == ".":
                continue
            elif board[r][col] in hs:
                return False
            else:
                hs.add(board[r][col])

        return True

    def helperrowcol(self, board, r, c):
        hs = set()

        for row in range(r, r + 3):
            for col in range(c, c + 3):
                if board[row][col] == ".":
                    continue
                elif board[row][col] in hs:
                    return False
                else:
                    hs.add(board[row][col])
        return True

