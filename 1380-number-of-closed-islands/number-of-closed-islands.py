class Solution:
    def closedIsland(self, grid: list[list[int]]) -> int:
        """
        Solution: BFS
        - Check if that is a closed island, which means no 0-cell on the edges
        - Time comp: O(MxN)
        - Spcae comp: O(MxN)
        """
        rows, cols = len(grid), len(grid[0])
        DIRS = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        visited = set()

        def bfs(r: int, c: int) -> bool:
            stack = [[r, c]]
            visited.add((r, c))
            is_island = True

            while stack:
                x, y = stack.pop()

                # check if cell on the 4-edges of the grid
                if not (1 <= x < rows - 1 and 1 <= y < cols - 1):
                    is_island = False
                
                for dx, dy in DIRS:
                    nx, ny = x + dx, y + dy
                    if not (0 <= nx < rows and 0 <= ny < cols):
                        continue
                    
                    if grid[nx][ny] == 0 and (nx, ny) not in visited:
                        stack.append([nx, ny])
                        visited.add((nx, ny))
            
            return is_island
        
        count = 0
        for r in range(rows):
            for c in range(cols):
                if (r, c) not in visited and grid[r][c] == 0:
                    count += bfs(r, c)
        
        return count