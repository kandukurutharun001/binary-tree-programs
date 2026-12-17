
from collections import deque

rows = int(input("Enter rows: "))
cols = int(input("Enter columns: "))

grid = []

for i in range(rows):
    row = list(map(int, input().split()))
    grid.append(row)

queue = deque()
fresh = 0

# Find rotten and fresh oranges
for i in range(rows):
    for j in range(cols):
        if grid[i][j] == 2:
            queue.append((i, j))
        elif grid[i][j] == 1:
            fresh += 1

minutes = 0

# Four directions: right, left, down, up
directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

while queue and fresh > 0:

    for i in range(len(queue)):

        x, y = queue.popleft()

        for dx, dy in directions:
            nx = x + dx
            ny = y + dy

            if (0 <= nx < rows and
                0 <= ny < cols and
                grid[nx][ny] == 1):

                grid[nx][ny] = 2
                fresh -= 1
                queue.append((nx, ny))

    minutes += 1

if fresh == 0:
    print("Output:", minutes)
else:
    print("Output: -1")
