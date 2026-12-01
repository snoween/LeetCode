class Solution:
    def shortestPathAllKeys(self, grid: list[str]) -> int:
        """
        Solution: BFS - state
        - The state will be a tuple of list of key
        - Denote as: 0: key not found yet, 1: key found
        - return when the sum of list = the total key in grid (shortest path to collect all keys)
        - If see a locker -> check if have a corresponding key or not
        -> if not, continue
        """
        # find the starting coors and count the total keys in the grid
        rows, cols = len(grid), len(grid[0])
        total_keys = 0
        start_x, start_y = 0, 0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == '@':
                    start_x, start_y = r, c
                elif grid[r][c].islower():
                    total_keys += 1
        
        # defind deque and visited, both hold the starting coors, init_key_state: list[int]
        init_key_state = tuple([0] * total_keys)
        queue = deque([(start_x, start_y, init_key_state)])
        visited = set((start_x, start_y, init_key_state))

        # BFS layer
        steps = 0
        DIRS = ((-1, 0), (1, 0), (0, -1), (0, 1))
        while queue:
            for _ in range(len(queue)):
                x, y, state = queue.popleft()

                # check if found enough keys 
                if sum(state) == total_keys:
                    return steps
                
                # check neighbors
                for dx, dy in DIRS:
                    nx, ny = x + dx, y + dy

                    # if out of grid -> continue
                    if not (0 <= nx < rows and 0 <= ny < cols):
                        continue
                    
                    cell = grid[nx][ny]
                    if cell == '#':     # if wall -> continue
                        continue
                    
                    if cell.isupper():  
                        locker_idx = ord(cell.lower()) - ord('a')
                        if state[locker_idx] == 0:  # no corresponding key -> continue
                            continue
                    
                    # if key -> change value in tuple by updating list
                    list_state = list(state)
                    if cell.islower():
                        key_idx = ord(cell) - ord('a')
                        list_state[key_idx] = 1
                    
                    # update queue and visited
                    next_state = (nx, ny, tuple(list_state))
                    if next_state not in visited:
                        queue.append(next_state)
                        visited.add(next_state)
            
            steps += 1
        
        return -1