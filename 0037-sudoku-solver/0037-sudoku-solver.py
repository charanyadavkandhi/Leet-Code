class Solution:
    def solveSudoku(self, board: List[List[str]]) -> None:
        row = [0]*9; col = [0]*9; box = [0]*9
        empty = []
        for i in range(9):
            for j in range(9):
                if board[i][j] == '.':
                    empty.append((i,j))
                else:
                    bit = 1 << (int(board[i][j]) - 1)
                    row[i] |= bit; col[j] |= bit; box[(i//3)*3+j//3] |= bit
        def solve(idx):
            if idx == len(empty): return True
            i, j = empty[idx]
            b = (i//3)*3 + j//3
            used = row[i] | col[j] | box[b]
            for d in range(9):
                bit = 1 << d
                if used & bit: continue
                board[i][j] = str(d+1)
                row[i] |= bit; col[j] |= bit; box[b] |= bit
                if solve(idx+1): return True
                row[i] ^= bit; col[j] ^= bit; box[b] ^= bit
            board[i][j] = '.'
            return False
        solve(0)