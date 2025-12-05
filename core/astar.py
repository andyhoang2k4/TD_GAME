import heapq

def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def a_star(grid, start, goal):
    rows, cols = len(grid), len(grid[0])
    open_set = []
    heapq.heappush(open_set, (0, start))

    came_from = {}
    g = {start: 0}

    while open_set:
        _, current = heapq.heappop(open_set)

        if current == goal:
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            return path[::-1]

        r, c = current
        for nr, nc in [(r+1,c), (r-1,c), (r,c+1), (r,c-1)]:

            if not (0 <= nr < rows and 0 <= nc < cols):
                continue

            if grid[nr][nc] == 1:
                continue

            new_g = g[current] + 1

            if (nr, nc) not in g or new_g < g[(nr, nc)]:
                g[(nr, nc)] = new_g
                f = new_g + heuristic((nr, nc), goal)
                heapq.heappush(open_set, (f, (nr, nc)))
                came_from[(nr, nc)] = current

    return None
