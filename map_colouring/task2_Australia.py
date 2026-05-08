import networkx as nx
import matplotlib.pyplot as plt

def is_safe(node, color, graph, assigned):
    for neighbor in graph.get(node, []):
        if neighbor in assigned and assigned[neighbor] == color:
            return False
    return True

def solve(nodes, graph, colors, assigned):
    if not nodes: return assigned
    current = nodes[0]
    for color in colors:
        if is_safe(current, color, graph, assigned):
            assigned[current] = color
            result = solve(nodes[1:], graph, colors, assigned.copy())
            if result: return result
    return None

# The Graph Connections
aus_graph = {
    "WA": ["NT", "SA"], "NT": ["WA", "SA", "Q"],
    "SA": ["WA", "NT", "Q", "NSW", "V"], "Q": ["NT", "SA", "NSW"],
    "NSW": ["Q", "SA", "V"], "V": ["SA", "NSW"], "T": []
}

# Run the AI Solver
nodes = list(aus_graph.keys())
available_colors = ["#3366ff", "#ff4d4d", "#33cc33"] # Blue, Red, Green
solution = solve(nodes, aus_graph, available_colors, {})

# Geographic positions to make the graph look like the actual map!
geo_positions = {
    "WA": (0, 5),    # West
    "NT": (3, 8),    # North Middle
    "SA": (3, 3),    # South Middle
    "Q": (6, 7),     # North East
    "NSW": (6, 3),   # Mid East
    "V": (5, 0),     # South East
    "T": (5, -3)     # Island way south
}

G = nx.Graph(aus_graph)
node_colors = [solution[node] for node in G.nodes()]

plt.figure(figsize=(8, 6))
nx.draw(
    G, geo_positions,
    with_labels=True,
    node_color=node_colors,
    node_size=3000,
    font_weight='bold',
    font_color='white',
    edge_color='gray',
    width=2
)

plt.title("Australia layout")
plt.savefig('australia.png', dpi=300)
plt.show()