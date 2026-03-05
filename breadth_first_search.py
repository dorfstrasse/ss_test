def bfs(root):

    if not root:
        return 0
    
    visited = []
    queue = deque([root])

    while queue:
        level_size = len(queue)
        current_level = []

        for i in range (level_size):
            node = queue.popleft()
            current_level.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        
        visited.append(current_level)
    
    return visited

root = bfs(1)
root.left = bfs(2)
root.right = bfs(3)
root.left.left = bfs(4)
root.right.left = bfs(5)
root.right.right = bfs(6)
root.right.left.left = bfs(7)