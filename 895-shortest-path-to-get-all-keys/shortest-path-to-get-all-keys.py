class Solution:
    def shortestPathAllKeys(self, grid: list[str]) -> int:
        """
        Solution: BFS 
        - Find the starting point, count all keys
        - 
        """
        rows, cols = len(grid), len(grid[0])
        DIRS = ((-1, 0), (1, 0), (0, -1), (0, 1))

        total_keys = 0
        start_r, start_c = 0, 0

        # loop through grid to find starting coordinates and count the total keys
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == '@':
                    start_r = r
                    start_c = c
                elif grid[r][c].islower():
                    total_keys += 1
        
        key_state = tuple([0] * total_keys)
        
        queue = deque([(start_r, start_c, key_state)])
        visited = {(start_r, start_c, key_state)}

        steps = 0

        while queue:
            for _ in range(len(queue)):
                curr_r, curr_c, state = queue.popleft()

                # check if find enough key 
                if sum(state) == total_keys:
                    return steps
                
                for x, y in DIRS:
                    new_r = x + curr_r
                    new_c = y + curr_c

                    if not (0 <= new_r < rows and 0 <= new_c < cols):
                        continue
                    
                    cell = grid[new_r][new_c]
                    if cell == '#':
                        continue
                    
                    if cell.isupper():
                        if state[ord(cell.lower()) - ord('a')] != 1:
                            continue

                    next_keys = list(state)
                    if cell.islower():
                        index = ord(cell.lower()) - ord('a')
                        next_keys[index] = 1
                    
                    next_state = (new_r, new_c, tuple(next_keys))
            
                    if next_state not in visited:
                        queue.append(next_state)
                        visited.add(next_state)
            
            steps += 1

        return -1
