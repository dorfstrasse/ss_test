# Mr. Lee has to travel various offices abroad to assist branches of each place. But he has a problem.
# The airfare would be real high as all offices he has to visit are in foreign countries. He wants to visit every
# location only one time and return home with the lowest expense. Help this company-caring man calculate the lowest expense.


# Input format
# Several test cases can be included in the inputs. T, the number of cases is given in the first row of the inputs. 
# After that, the test cases as many as T (T ≤ 30) are given in a row. N, the number of offices to visit is given on
# the first row per each test case. At this moment, No. 1 office is regarded as his company (Departure point). 
# (1 ≤ N ≤ 12) Airfares are given to move cities in which branches are located from the second row to N number rows.
# i.e. jth number of ith row is the airfare to move from ith city to jth city. If it is impossible to move between
# two cities, it is given as zero.

# Output format
# Output the minimum airfare used to depart from his company, visit all offices, and then return his company on the 
# first row per each test case.

# Example of Input

# 3
# 5
# 0 14 4 10 20
# 14 0 7 8 7
# 4 5 0 7 16
# 11 7 9 0 2
# 18 7 17 4 0
# 5
# 9 9 2 9 5
# 6 3 5 1 5
# 1 8 3 3 3
# 6 0 9 6 8
# 6 6 9 4 8
# 3
# 0 2 24
# 3 0 2
# 0 4 0

# Example of Output

# 30
# 18
# CUSTOM - 31 <- 4

import sys
sys.setrecursionlimit(10**7)

def min_cost_mr_lee(arr, visited, count, cost, src):
    global result, N

    # Base case: semua kota sudah dikunjungi (kecuali 0)
    if count == N - 1:
        # pastikan ada jalur balik ke kota 0
        if arr[src][0] != 0:
            result = min(result, cost + arr[src][0])
        return

    # Recursive case
    for i in range(N):
        if not visited[i] and arr[src][i] != 0:
            visited[i] = True
            min_cost_mr_lee(arr, visited, count + 1, cost + arr[src][i], i)
            visited[i] = False


T = int(input())

for _ in range(T):
    N = int(input())
    arr = [list(map(int, input().split())) for _ in range(N)]
    
    visited = [False] * N
    visited[0] = True
    
    result = float('inf')
    
    min_cost_mr_lee(arr, visited, 0, 0, 0)
    
    if result != float('inf'):
        print(result)
    else:
        print(-1)
