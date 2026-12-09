class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        """
        Solution: BFS
        - Use visited[set] to manage the visited cells
        - Apply BFS on the cell '1' if it is not in visited
        """
        rows, cols = len(grid), len(grid[0])
        visited = set()
        DIRS = ((-1, 0), (1, 0), (0, -1), (0, 1))

        def bfs(r: int, c: int) -> bool:
            stack= [(r, c)]

            while stack:
                x, y = stack.pop()
                # check neighbors
                for dx, dy in DIRS:
                    nx, ny = x + dx, y + dy
                    if not (0 <= nx < rows and 0 <= ny < cols):
                        continue
                    
                    cell = grid[nx][ny]
                    if cell == '1' and (nx, ny) not in visited:
                        stack.append((nx, ny))
                        visited.add((nx, ny))
        
        count = 0
        for r in range(rows):
            for c in range(cols):
                if (r, c) not in visited and grid[r][c] == '1':
                    visited.add((r, c))
                    bfs(r, c)
                    count += 1
        
        return count