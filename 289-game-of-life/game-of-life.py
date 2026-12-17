class Solution:
    def gameOfLife(self, board: list[list[int]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        DIRS = [(-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (-1, 1), (1, 1), (1, -1)]
        coor = defaultdict(int)

        m, n = len(board), len(board[0])
        for i in range(m):
            for j in range(n):
                cell = board[i][j]
                total = 0
                for x, y in DIRS:
                    nx, ny = i + x, j + y
                    if not (0 <= nx < m and 0 <= ny < n):
                        continue
                    total += board[nx][ny]
                
                dead = 8 - total
                if total < 2:
                    coor[(i, j)] &= 0
                if 2 <= total <= 3:
                    if cell == 1:
                        continue
                    elif total == 3 and cell == 0:
                        coor[(i, j)] = 1
                if total > 3:
                    coor[(i, j)] = 0
        
        for key, val in coor.items():
            r, c = key
            board[r][c] = val