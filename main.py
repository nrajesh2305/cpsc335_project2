# CPSC 335 Project 2
# Name: Nithin Rajesh
# Problem 1: Shortest Escape Path (BFS)
# Problem 2: Boats to Save People (Greedy)

from collections import deque

# Problem 1: BFS Shortest Path
def shortest_escape_path(grid, start, target):
    rows = len(grid)
    cols = len(grid[0])

    # Directions: up, down, left, right
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    # Visited array
    visited = [[False for _ in range(cols)] for _ in range(rows)]

    queue = deque()
    sx, sy = start
    tx, ty = target

    # Add starting point
    queue.append((sx, sy, 0))
    visited[sx][sy] = True

    while queue:
        x, y, dist = queue.popleft()

        # If target reached
        if (x, y) == (tx, ty):
            return dist

        # Explore neighbors
        for dx, dy in directions:
            nx, ny = x + dx, y + dy

            # Check bounds + open cell + not visited
            if 0 <= nx < rows and 0 <= ny < cols:
                if grid[nx][ny] == 0 and not visited[nx][ny]:
                    visited[nx][ny] = True
                    queue.append((nx, ny, dist + 1))

    return -1


# Problem 2: Boats to Save People
def min_boats(people, limit):
    people.sort()  # Sort weights (O(n log n))

    left = 0
    right = len(people) - 1
    boats = 0

    while left <= right:
        # If lightest + heaviest fit together
        if people[left] + people[right] <= limit:
            left += 1

        # Always move the heaviest
        right -= 1
        boats += 1

    return boats

# MAIN TESTS
if __name__ == "__main__":

    # Problem 1
    grid1 = [
        [0,0,1,0,0,0],
        [1,0,1,0,1,0],
        [0,0,0,0,1,0],
        [0,1,1,0,0,0],
        [0,0,0,1,1,0],
        [1,1,0,0,0,0]
    ]

    grid2 = [
        [0,0,0,1,0,0],
        [1,1,0,1,0,1],
        [0,0,0,1,0,0],
        [0,1,1,1,1,0],
        [0,0,0,1,0,0],
        [0,1,0,1,0,0]
    ]

    start = (0, 0)
    target = (5, 5)

    print("Problem 1 Results:")
    print("Example 1 Output:", shortest_escape_path(grid1, start, target))  # Expected: 10
    print("Example 2 Output:", shortest_escape_path(grid2, start, target))  # Expected: -1

    print()

    # Problem 2
    people1 = [3, 2, 2, 1]
    limit1 = 3

    people2 = [3, 5, 3, 4, 2, 2, 1, 4, 1]
    limit2 = 5

    print("Problem 2 Results:")
    print("Example 1 Output:", min_boats(people1, limit1))  # Expected: 3
    print("Example 2 Output:", min_boats(people2, limit2))  # Expected: 5