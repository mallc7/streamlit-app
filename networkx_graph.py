import networkx as nx
import random
import matplotlib.pyplot as plt

# ----------------- Experiment 1: Basic Graphs -----------------
def nx_create_complete(n):
    return nx.complete_graph(n)

def nx_create_cycle(n):
    return nx.cycle_graph(n)

def nx_create_path(n):
    return nx.path_graph(n)

def nx_create_bipartite(r, s):
    return nx.complete_bipartite_graph(r, s)

# ----------------- Experiment 2: Isomorphism -----------------
def nx_check_isomorphism(G1, G2):
    is_iso = nx.is_isomorphic(G1, G2)
    if is_iso:
        # Find bijection
        # nx.isomorphism.GraphMatcher can retrieve the mapping
        GM = nx.isomorphism.GraphMatcher(G1, G2)
        if GM.is_isomorphic():
            return True, GM.mapping
    return False, None

# ----------------- Experiment 3: Subgraphs -----------------
def nx_generate_subgraphs(G, induced_nodes, spanning_edges, edge_induced_edges):
    # Induced subgraph
    G_induced = G.subgraph(induced_nodes).copy()
    
    # Spanning subgraph (needs all nodes)
    G_spanning = nx.Graph()
    G_spanning.add_nodes_from(G.nodes())
    G_spanning.add_edges_from(spanning_edges)
    
    # Edge-induced subgraph
    G_edge_induced = G.edge_subgraph(edge_induced_edges).copy()
    
    return G_spanning, G_induced, G_edge_induced

# ----------------- Experiment 4: Havel-Hakimi -----------------
def nx_havel_hakimi(degree_sequence):
    is_graph = nx.is_graphical(degree_sequence)
    if is_graph:
        return True, nx.havel_hakimi_graph(degree_sequence)
    return False, None

# ----------------- Experiment 5: Line Graph -----------------
def nx_line_graph(G):
    return nx.line_graph(G)

# ----------------- Experiment 6: Kruskal's MST -----------------
def nx_kruskal(G):
    mst = nx.minimum_spanning_tree(G, algorithm='kruskal')
    mst_edges = sorted(list(mst.edges(data=True)), key=lambda x: x[2].get('weight', 1))
    
    # Build steps (similar format as custom Kruskal)
    steps = []
    current_edges = []
    total_weight = 0
    
    for u, v, data in mst_edges:
        w = data.get('weight', 1)
        prev_weight = total_weight
        total_weight += w
        current_edges.append((u, v, w))
        steps.append(((u, v, w), list(current_edges), prev_weight, total_weight, f"Select edge ({u}-{v}) with weight {w}."))
        
    return mst, total_weight, steps

# ----------------- Experiment 7: Shortest Path -----------------
def nx_dijkstra(G, source):
    distances = nx.single_source_dijkstra_path_length(G, source)
    paths = nx.single_source_dijkstra_path(G, source)
    return distances, paths

# ----------------- Experiment 8: Walks, Trails, Paths -----------------
def nx_closed_walk(G, start, length=6):
    walk = [start]
    current = start
    random.seed(42)
    for _ in range(length - 1):
        neighbors = list(G.neighbors(current))
        if not neighbors:
            break
        current = random.choice(neighbors)
        walk.append(current)
    if walk[-1] != start:
        # try to force returning to start if there's a path
        try:
            path_back = nx.shortest_path(G, walk[-1], start)
            if len(path_back) > 1:
                walk.extend(path_back[1:])
            else:
                walk.append(start)
        except nx.NetworkXNoPath:
            walk.append(start)
    return walk

def nx_trail(G, start):
    visited_edges = set()
    path = [start]
    def dfs(u):
        neighbors = sorted(list(G.neighbors(u)))
        for v in neighbors:
            edge = tuple(sorted((u, v)))
            if edge not in visited_edges:
                visited_edges.add(edge)
                path.append(v)
                dfs(v)
                break
    dfs(start)
    return path

def nx_simple_path(G, start):
    visited = set()
    path = []
    def dfs(v):
        visited.add(v)
        path.append(v)
        neighbors = sorted(list(G.neighbors(v)))
        for neighbor in neighbors:
            if neighbor not in visited:
                dfs(neighbor)
                break
    dfs(start)
    return path

# ----------------- Experiment 9: Eulerian circuit -----------------
def nx_eulerian_circuit(G):
    is_euler = nx.is_eulerian(G)
    has_path = nx.has_eulerian_path(G)
    
    circuit = []
    if is_euler:
        circuit = [u for u, v in nx.eulerian_circuit(G)]
        if circuit:
            circuit.append(circuit[0])  # Complete the cycle for list representation
    elif has_path:
        path = list(nx.eulerian_path(G))
        circuit = [path[0][0]] + [v for u, v in path]
        
    return is_euler, has_path, circuit

# ----------------- Experiment 10: Hamiltonian Cycle -----------------
# NetworkX doesn't have an exact Hamiltonian cycle checker for general graphs,
# so we use the custom backtracking approach on the NetworkX graph's adjacency list.
def nx_hamiltonian_cycle(G, start):
    n = len(G.nodes)
    path = [start]
    visited = set([start])

    def backtrack(current):
        if len(path) == n:
            if start in G.neighbors(current):
                return True
            return False

        for neighbor in sorted(list(G.neighbors(current))):
            if neighbor not in visited:
                visited.add(neighbor)
                path.append(neighbor)

                if backtrack(neighbor):
                    return True

                path.pop()
                visited.remove(neighbor)

        return False

    if backtrack(start):
        path.append(start)
        return path
    return None

# ----------------- Experiment 11: Greedy Graph Coloring -----------------
def nx_greedy_coloring(G, strategy="largest_first"):
    coloring = nx.coloring.greedy_color(G, strategy=strategy)
    chromatic_num = len(set(coloring.values()))
    return coloring, chromatic_num
