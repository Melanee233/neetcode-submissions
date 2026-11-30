class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = defaultdict(set)
        cols = defaultdict(set)
        squares = defaultdict(set)

        for i in range(9):
            for j in range(9):
                if board[i][j] != "." and board[i][j] not in rows[j] and board[i][j] not in cols[i] and board[i][j] not in squares[(j//3, i//3)]:
                    rows[j].add(board[i][j])
                    cols[i].add(board[i][j])
                    squares[(j//3, i//3)].add(board[i][j])
                elif board[i][j] != ".":
                    return False

        return True