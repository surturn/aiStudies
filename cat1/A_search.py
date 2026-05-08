import heapq
# 1. THE DATA: Graph and Heuristics
# Format: { 'City': [('Neighbor', distance_cost)] }
graph = {
    'Arad': [('Zerind', 75), ('Sibiu', 140), ('Timisoara', 118)],
    'Zerind': [('Arad', 75), ('Oradea', 71)],
    'Oradea': [('Zerind', 71), ('Sibiu', 151)],
    'Sibiu': [('Arad', 140), ('Oradea', 151), ('Fagaras', 99), ('Rimnicu', 80)],
    'Timisoara': [('Arad', 118), ('Lugoj', 111)],
    'Lugoj': [('Timisoara', 111), ('Mehadia', 70)],
    'Mehadia': [('Lugoj', 70), ('Drobeta', 75)],
    'Drobeta': [('Mehadia', 75), ('Craiova', 120)],
    'Craiova': [('Drobeta', 120), ('Rimnicu', 146), ('Pitesti', 138)],
    'Rimnicu': [('Sibiu', 80), ('Craiova', 146), ('Pitesti', 97)],
    'Fagaras': [('Sibiu', 99), ('Bucharest', 211)],
    'Pitesti': [('Rimnicu', 97), ('Craiova', 138), ('Bucharest', 101)],
    'Bucharest': [('Fagaras', 211), ('Pitesti', 101), ('Giurgiu', 90), ('Urziceni', 85)],
    'Giurgiu': [('Bucharest', 90)],
    'Urziceni': [('Bucharest', 85)]
}

# The heuristic guess assumption- straight-line distance to Bucharest
heuristic = {
    'Arad': 366, 'Bucharest': 0, 'Craiova': 160, 'Drobeta': 242,
    'Eforie': 161, 'Fagaras': 176, 'Giurgiu': 77, 'Hirsova': 151,
    'Iasi': 226, 'Lugoj': 244, 'Mehadia': 241, 'Neamt': 234,
    'Oradea': 380, 'Pitesti': 100, 'Rimnicu': 193, 'Sibiu': 253,
    'Timisoara': 329, 'Urziceni': 80, 'Vaslui': 199, 'Zerind': 374
}



# 2. A* ALGORITHM

def astar(graph, heuristic, start, goal):
    # Priority queue items look like this
    # Start city has a g_score of 0.
    start_f = 0 + heuristic[start]
    queue = [(start_f, 0, start, [start])]

    visited = set()  # Keep track of fully explored cities so we don't go backwards

    while queue:
        f, g, current_city, path = heapq.heappop(queue)


        if current_city == goal:
            return path, g

        if current_city in visited:
            continue

        visited.add(current_city)

        # 4. Look at all the neighbors of the current city
        for neighbor, distance in graph.get(current_city, []):
            if neighbor not in visited:
                # Calculate the new costs
                new_g = g + distance  # Cost so far + cost to neighbor
                new_f = new_g + heuristic[neighbor]  # New cost + guess from neighbor to goal

                # Add the new path to the queue
                heapq.heappush(queue, (new_f, new_g, neighbor, path + [neighbor]))

    return None, 0  # Return nothing if no path is found



# 3. RUN THE CODE

if __name__ == "__main__":
    path, cost = astar(graph, heuristic, 'Arad', 'Bucharest')
    print("Optimal Path:", path)
    print("Total Distance:", cost, "km")