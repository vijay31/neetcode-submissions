class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows, columns, boxes = defaultdict(set), defaultdict(set), defaultdict(set)

        for row in range(9):
            for col in range(9):
                d = board[row][col]
                if board[row][col] == '.':
                    continue                

                b = (row // 3) * 3 + (col // 3)

                if d in rows[row] or d in columns[col] or d in boxes[b]:
                    return False

                rows[row].add(d)
                columns[col].add(d)
                boxes[b].add(d)
        return True

