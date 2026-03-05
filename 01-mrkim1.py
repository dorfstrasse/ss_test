T = 10

for test_case in range(1, T+1):
    import sys


    line = list(map(int, input().split()))
    N = line[0]
    data = line[1:]


    office = (data[0], data[1])
    home = (data[2], data[3])
    customers = []
    for i in range(4, len(data), 2):
        customers.append((data[i], data[i + 1]))
    

    min_dist = [float('inf')]
    full_mask = (1 << N) - 1


    def get_dist(a, b):
        return abs(a[0] - b[0]) + abs(a[1] - b[1])
    
    def solve(curr_pos, mask, total_dist):
        if total_dist >= min_dist[0]:
            return
        if mask == full_mask:
            final_dist = total + get_dist(curr_pos, home)
            if final_dist < min_dist[0]:
                min_dist[0] = final_dist
            return
        for i in range(N):
            if not (mask & (1 << i)):
                solve(customers[i], mask | (1 << i), total_dist + get_dist(curr_pos, customers[i]))
        
    solve(office, 0, 0)
    print("#%d %d" % (test_case, min_dist[0]))
    continue