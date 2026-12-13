class Solution:
    def solve(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        """
        Solution: BFS
        - Check if that is closed island - no cells on edges
        - If closed island -> change that island to 'X'
        """
        rows, cols = len(board), len(board[0])
        DIRS = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        visited = set()

        def bfs(r: int, c: int) -> list[list[int]]:
            stack = [[r, c]]
            visited.add((r, c))
            is_island = True
            coor = []

            while stack:
                x, y = stack.pop()
                coor.append([x, y])
                # check if cell is on the boundaries
                if not (1 <= x < rows - 1 and 1 <= y < cols - 1):
                    is_island = False
                
                for dx, dy in DIRS:
                    nx, ny = x + dx, y + dy

                    if not (0 <= nx < rows and 0 <= ny < cols):
                        continue
                    
                    if (nx, ny) not in visited and board[nx][ny] == 'O':
                        stack.append([nx, ny])
                        visited.add((nx, ny))
            
            return coor if is_island else []
        
        for r in range(rows):
            for c in range(cols):
                if (r, c) not in visited and board[r][c] == 'O':
                    list_coor = bfs(r, c)
                    for pair in list_coor:
                        x, y = pair
                        board[x][y] = 'X'
                