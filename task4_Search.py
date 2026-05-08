from collections import deque

# 1. The Graph
graph = {
    'A': ['B', 'E', 'D'],
    'B': ['A', 'C', 'D'],
    'C': ['B', 'G'],
    'D': ['A', 'B', 'F'],
    'E': ['A', 'F'],
    'F': ['D', 'E', 'G', 'H'],
    'G': ['C', 'F'],
    'H': ['F', 'I'],
    'I': ['H']
}

# BREADTH-FIRST SEARCH (BFS)
# Uses a queue deque - First In, First Out

def bfs(graph, start, goal):
    queue = deque([[start]])  # Store the paths, starting with just the first node
    visited = set([start])    # Keep track of where we've been

    while queue:
        path = queue.popleft()       # Grab the oldest path from the front
        current_node = path[-1]

        if current_node == goal:
            return path

        for neighbor in graph[current_node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(path + [neighbor]) # Add the new path to the back

    return None



# DEPTH-FIRST SEARCH (DFS)
# Uses a stack list - Last In, First Out

def dfs(graph, start, goal):
    stack = [[start]]         # Store the paths, starting with just the first node
    visited = set()           # Keep track of where we've been

    while stack:
        path = stack.pop()           # Grab the NEWEST path from the top
        current_node = path[-1]

        if current_node == goal:
            return path

        if current_node not in visited:
            visited.add(current_node)

            for neighbor in graph[current_node]:
                if neighbor not in visited:
                    stack.append(path + [neighbor]) # Add the new longer path to the top

    return None


# RUN THE CODE

if __name__ == "__main__":
    start_node = 'A'
    goal_node = 'G'

    print("BFS Path:", bfs(graph, start_node, goal_node))
    print("DFS Path:", dfs(graph, start_node, goal_node))