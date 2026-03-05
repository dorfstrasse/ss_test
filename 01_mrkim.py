# Mr. Kim has to deliver refrigerators to N customers. From the office, he is going to visit all the customers and then return to his home. 
# Each location of the office, his home, and the customers is given in the form of integer coordinates (x,y) (0≤x≤100, 0≤y≤100) . 
# The distance between two arbitrary locations (x1, y1) and (x2, y2) is computed by |x1-x2| + |y1-y2|, where |x| denotes the absolute value 
# of x; for instance, |3|=|-3|=3. The locations of the office, his home, and the customers are all distinct. You should plan an optimal way 
# to visit all the N customers and return to his among all the possibilities.
# You are given the locations of the office, Mr. Kim’s home, and the customers; the number of the customers is in the range of 5 to 10. 
# Write a program that, starting at the office, finds a (the) shortest path visiting all the customers and returning to his home. 
# Your program only have to report the distance of a (the) shortest path.

# Constraints

# 5≤N≤10. Each location (x,y) is in a bounded grid, 0≤x≤100, 0≤y≤100, and x, y are integers.

# Input

# You are given 10 test cases. Each test case consists of two lines; the first line has N, the number of the customers, and the 
# following line enumerates the locations of the office, Mr. Kim’s home, and the customers in sequence. Each location consists of 
# the coordinates (x,y), which is reprensented by ‘x y’.

# Output

# Output the 10 answers in 10 lines. Each line outputs the distance of a (the) shortest path. Each line looks like ‘#x answer’ 
# where x is the index of a test case. ‘#x’ and ‘answer’ are separated by a space.

# I/O Example

# Input (20 lines in total. In the first test case, the locations of the office and the home are (0, 0) and (100, 100) respectively, 
# and the locations of the customers are (70, 40), (30, 10), (10, 5), (90, 70), (50, 20).)

# 5 ← Starting test case #1
# 0 0 100 100 70 40 30 10 10 5 90 70 50 20

# 6 ← Starting test case #2
# 88 81 85 80 19 22 31 15 27 29 30 10 20 26 5 14

# 10 ← Starting test case #3
# 39 9 97 61 35 93 62 64 96 39 36 36 9 59 59 96 61 7 64 43 43 58 1 36

# Output (10 lines in total)

# #1 200
# #2 304
# #3 366

#================================================================================================================================================

data_input = """
5
0 0 100 100 70 40 30 10 10 5 90 70 50 20
6
88 81 85 80 19 22 31 15 27 29 30 10 20 26 5 14
10
39 9 97 61 35 93 62 64 96 39 36 36 9 59 59 96 61 7 64 43 43 58 1 36
4
10 10 90 90 20 20 30 30 40 40 50 50
5
0 100 100 0 10 90 20 80 30 70 40 60 50 50
6
5 5 95 95 10 10 20 20 30 30 40 40 50 50 60 60
7
0 50 100 50 10 10 20 20 30 30 40 40 50 50 60 60 70 70
8
50 0 50 100 10 90 20 80 30 70 40 60 60 40 70 30 80 20 90 10
5
25 25 75 75 10 20 20 30 30 40 40 50 50 60
5
1 1 99 99 10 90 20 80 30 70 40 60 50 50
""".strip().splitlines()

def dist(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

idx = 0
tc = 1

while idx < len(data_input):
    
    # get coordinate
    _ = int(data_input[idx])
    idx += 1 # buat skip row nomer #2, #3, #4 gitu
    data = list(map(int, data_input[idx].split())) #
    idx += 1

    # mark coordinate office and home
    office = (data[0], data[1])
    home = (data[2], data[3])

    customers = []
    for p in range(4, len(data), 2):
        customers.append((data[p], data[p + 1]))

    N = len(customers)
    FULL = (1 << N) - 1
    ans = [float('inf')]

    def dfs(cur, mask, total):
        if total >= ans[0]:
            return
        if mask == FULL:
            ans[0] = min(ans[0], total + dist(cur, home))
            return
        for i in range(N):
            if not (mask & (1 << i)):
                dfs(
                    customers[i],
                    mask | (1 << i),
                    total + dist(cur, customers[i])
                )

    dfs(office, 0, 0)
    print(f"#{tc} {ans[0]}")
    tc += 1

# =====================================================================================================================================================================
