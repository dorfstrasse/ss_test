# Raka wants to climb a rock from a starting point to the destination point. Given a map of the rock mountain which N = height, M = width. In the map, character '-' is the possible foot place spot (where he can climb). He can freely move up/down at vertical spots which '-' exists sequentially. It's impossible to move horizontally in case '-' is not consecutive in the same height level. The maximum height of moving from the starting point to the destination point is the level of difficulty of rock climbing . The total distance of movement is not important.
# There is more than one path from the starting point to the destination point. 
# Output: The minimum level of difficulty of all rock climbing paths level.

# N = height, M = width. In the map, character '-' is the possible foot place spot (where he can climb)

# Sample Input:

# 5 > Total Input. Kalo 5, bakal ada 5 soal
# 5 8 > N, M
# 1 1 1 1 0 0 0 0
# 0 0 0 3 0 1 1 1
# 1 1 1 0 0 1 0 0
# 0 0 0 0 0 0 1 0
# 2 1 1 1 1 1 1 1
# 5 6
# 2 1 0 0 0 0
# 1 1 1 0 1 3
# 0 0 1 0 1 1
# 0 0 1 1 1 0
# 2 0 0 0 1 0
# 15 18
# 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3
# 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
# 1 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1
# 1 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 1
# 1 0 1 0 0 0 0 0 0 0 0 0 0 0 0 1 0 1
# 1 0 1 0 1 1 1 1 1 1 1 1 1 1 0 1 0 1
# 1 0 1 0 1 0 0 0 0 0 0 0 0 1 0 1 0 1
# 1 0 1 0 1 0 1 1 1 1 1 1 0 1 0 1 0 1
# 1 0 1 0 1 0 1 0 0 0 0 1 0 1 0 1 0 1
# 1 0 1 0 1 0 1 0 1 1 0 1 0 1 0 1 0 1
# 1 0 1 0 1 0 1 0 0 1 0 1 0 1 0 1 0 1
# 1 0 1 0 1 0 1 1 1 1 0 1 0 1 0 1 0 1
# 1 0 0 0 1 0 0 0 0 0 0 1 0 0 0 1 0 1
# 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
# 2 1 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0

# Sample Output:
# 2

#================================================================================================================================================

data = """
5
5 8
1 1 1 1 0 0 0 0
0 0 0 3 0 1 1 1
1 1 1 0 0 1 0 0
0 0 0 0 0 0 1 0
2 1 1 1 1 1 1 1
5 6
0 0 0 3 0 0
0 1 1 1 1 0
0 1 0 0 0 0
0 1 0 0 0 0
2 1 1 1 1 1
15 18
0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3
0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0
0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0
0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0
0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0
0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0
0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0
0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0
2 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
4 4
1 1 1 3
0 0 0 0
0 0 0 0
2 1 1 1
3 4
0 0 0 3
0 0 0 0
2 1 1 1"""

lines = iter(data.strip().splitlines()) # if use data
input = lambda: next(lines)             # if use data

T = int(input())

for test_case in range(1, T+1):
    # --- Start of Algorithm ---
    from collections import deque

    N, M = map(int, input().split())
    grid = [list(map(int, input().split())) for _ in range(N)]

    # cari start & goal
    for i in range(N):
        for j in range(M):
            if grid[i][j] == 2:
                sx, sy = i, j
            if grid[i][j] == 3:
                gx, gy = i, j

    def can_climb(max_diff):
        visited = [[False]*M for _ in range(N)]
        q = deque()
        q.append((sx, sy))
        visited[sx][sy] = True

        while q:
            x, y = q.popleft()

            if (x, y) == (gx, gy):
                return True

            for dx, dy in [(-1,0),(1,0),(0,-1),(0,1)]:
                nx, ny = x + dx, y + dy

                if 0 <= nx < N and 0 <= ny < M:
                    if visited[nx][ny]:
                        continue
                    if grid[nx][ny] == 0:
                        continue

                    # horizontal restriction
                    if dx == 0:
                        if not (grid[x][y] in [1,2] and grid[nx][ny] in [1,3]):
                            continue

                    # vertical constraint
                    if abs(nx - x) > max_diff:
                        continue

                    visited[nx][ny] = True
                    q.append((nx, ny))

        return False

    left, right = 0, N
    answer = N

    while left <= right:
        mid = (left + right) // 2

        if can_climb(mid):
            answer = mid
            right = mid - 1
        else:
            left = mid + 1

    # print(answer)
            
    # --- End of Algorithm ---

    # print("#%d" % test_case)          # if use data
    print("#%d %d" % (test_case, answer))