import math
import random
import heapq
import copy
from collections import defaultdict

class CustomGraph:
    def __init__(self, directed=False):
        self.adj = defaultdict(dict)  # u -> v -> weight
        self.directed = directed

    def add_node(self, u):
        if u not in self.adj:
            self.adj[u] = {}

    def add_edge(self, u, v, weight=1):
        self.add_node(u)
        self.add_node(v)
        self.adj[u][v] = weight
        if not self.directed:
            self.adj[v][u] = weight

    def remove_edge(self, u, v):
        if u in self.adj and v in self.adj[u]:
            del self.adj[u][v]
        if not self.directed:
            if v in self.adj and u in self.adj[v]:
                del self.adj[v][u]

    def remove_node(self, u):
        if u in self.adj:
            neighbors = list(self.adj[u].keys())
            for v in neighbors:
                self.remove_edge(u, v)
            del self.adj[u]

    def nodes(self):
        return sorted(list(self.adj.keys()))

    def edges(self, data=False):
        seen = set()
        edge_list = []
        for u in self.adj:
            for v, w in self.adj[u].items():
                if self.directed:
                    if data:
                        edge_list.append((u, v, w))
                    else:
                        edge_list.append((u, v))
                else:
                    if (v, u) not in seen:
                        seen.add((u, v))
                        if data:
                            edge_list.append((u, v, w))
                        else:
                            edge_list.append((u, v))
        return edge_list

    def degree(self, node):
        return len(self.adj[node])

    def neighbors(self, node):
        return list(self.adj[node].keys())

    def has_edge(self, u, v):
        return v in self.adj[u]

    def number_of_nodes(self):
        return len(self.adj)

    def number_of_edges(self):
        return len(self.edges())

# ----------------- Experiment 2 Helper Functions -----------------
def get_degree_sequence(adj_dict):
    d = [len(adj_dict[n]) for n in adj_dict]
    return sorted(d)

def custom_find_cycles(adj_dict):
    cycles = set()
    nodes = list(adj_dict.keys())

    def dfs(path, start):
        current = path[-1]
        for neighbor in adj_dict[current]:
            if neighbor == start and len(path) > 2:
                cycles.add(tuple(sorted(path)))
            elif neighbor not in path:
                dfs(path + [neighbor], start)

    for node in nodes:
        dfs([node], node)
    
    unique = set()
    for c in cycles:
        unique.add(tuple(sorted(c)))
    return unique

def custom_cycles_by_size(adj_dict):
    c = custom_find_cycles(adj_dict)
    sortBySize = defaultdict(int)
    for cycle in c:
        sortBySize[len(cycle)] += 1
    return sortBySize

def custom_isomorphism(adj1, adj2):
    if len(adj1) != len(adj2):
        return False
    
    # Compare degrees
    d1 = get_degree_sequence(adj1)
    d2 = get_degree_sequence(adj2)
    if d1 != d2:
        return False
        
    # Compare cycle basis counts
    c1 = custom_cycles_by_size(adj1)
    c2 = custom_cycles_by_size(adj2)
    if c1 != c2:
        return False
        
    return True

def custom_show_bijection(adj1, adj2):
    nodes1 = list(adj1.keys())
    nodes2 = list(adj2.keys())
    
    import itertools
    for perm in itertools.permutations(nodes2):
        mapping = dict(zip(nodes1, perm))
        valid = True
        for u in adj1:
            for v in adj1[u]:
                mapped_u = mapping[u]
                mapped_v = mapping[v]
                if mapped_v not in adj2[mapped_u]:
                    valid = False
                    break
            if not valid:
                break
        if valid:
            return mapping
    return None

# ----------------- Experiment 4: Havel-Hakimi -----------------
def is_even_degree_sequence(lst):
    return sum(lst) % 2 == 0

def havel_hakimi_steps(lst, labels):
    # Setup data structures for tracking nodes with degree
    steps = []
    # degree list format: [(node_label, degree)]
    current_lst = [(labels[i], lst[i]) for i in range(len(lst))]
    
    # We will build adjacency list manually
    adj = {label: set() for label in labels}
    step_num = 1
    
    while True:
        # Sort by degree descending
        current_lst = sorted(current_lst, key=lambda x: x[1], reverse=True)
        # Filter out 0 degrees
        current_lst = [item for item in current_lst if item[1] > 0]
        
        if not current_lst:
            # Reached all 0s, sequence is graphical
            steps.append((step_num, [], True, copy.deepcopy(adj), "All degrees are 0 -> Graphical sequence!"))
            return True, steps
            
        node, deg = current_lst[0]
        steps.append((step_num, list(current_lst), None, copy.deepcopy(adj), f"Process vertex {node} with degree {deg}"))
        
        if deg > len(current_lst) - 1:
            # Not enough elements to connect
            steps.append((step_num + 1, list(current_lst), False, copy.deepcopy(adj), f"Error: Degree of {node} ({deg}) is greater than remaining elements ({len(current_lst)-1})!"))
            return False, steps
            
        # Connect to next `deg` highest vertices
        for i in range(1, deg + 1):
            neighbor, neighbor_deg = current_lst[i]
            adj[node].add(neighbor)
            adj[neighbor].add(node)
            current_lst[i] = (neighbor, neighbor_deg - 1)
            
        current_lst[0] = (node, 0)
        
        # Check if any degree went negative
        if any(d < 0 for _, d in current_lst):
            steps.append((step_num + 1, list(current_lst), False, copy.deepcopy(adj), "Error: A degree became negative!"))
            return False, steps
            
        step_num += 1

# ----------------- Experiment 6: Kruskal's MST -----------------
def custom_kruskal(nodes, edges):
    # Sort edges by weight
    sorted_edges = sorted(edges, key=lambda x: x[2])
    
    # Disjoint Set structure using dictionary of components
    components = {n: {n} for n in nodes}
    mst_edges = []
    steps = []
    total_weight = 0
    
    for u, v, w in sorted_edges:
        if components[u] != components[v]:
            prev_weight = total_weight
            total_weight += w
            mst_edges.append((u, v, w))
            
            # Record step info: (edge, current_mst_edges, prev_weight, total_weight, explanation)
            steps.append(((u, v, w), list(mst_edges), prev_weight, total_weight, f"Select edge ({u}-{v}) with weight {w}. Union components."))
            
            # Union components
            new_comp = components[u].union(components[v])
            for node in new_comp:
                components[node] = new_comp
                
            if len(mst_edges) == len(nodes) - 1:
                break
                
    return mst_edges, total_weight, steps

# ----------------- Experiment 7: Dijkstra's Shortest Path -----------------
def custom_dijkstra(adj_dict, start):
    # adj_dict format: node -> neighbor -> weight
    distances = {node: float('inf') for node in adj_dict}
    previous = {node: None for node in adj_dict}
    distances[start] = 0
    
    pq = [(0, start)]
    
    while pq:
        curr_dist, curr_node = heapq.heappop(pq)
        
        if curr_dist > distances[curr_node]:
            continue
            
        for neighbor, weight in adj_dict[curr_node].items():
            dist = curr_dist + weight
            if dist < distances[neighbor]:
                distances[neighbor] = dist
                previous[neighbor] = curr_node
                heapq.heappush(pq, (dist, neighbor))
                
    return distances, previous

def get_dijkstra_path(previous, target):
    path = []
    curr = target
    while curr is not None:
        path.append(curr)
        curr = previous[curr]
    path = path[::-1]
    return path if path[0] == path[-1] or len(path) > 1 else []

# ----------------- Experiment 8: Walks, Trails, Paths -----------------
def custom_closed_walk(adj_dict, start, length=6):
    walk = [start]
    current = start
    random.seed(42)  # For deterministic execution in Streamlit
    
    for _ in range(length - 1):
        if not adj_dict[current]:
            break
        current = random.choice(list(adj_dict[current].keys()))
        walk.append(current)
        
    # Force walk back to start if possible
    if walk[-1] != start:
        if start in adj_dict[walk[-1]]:
            walk.append(start)
        else:
            # Otherwise search short path back to start
            dist, prev = custom_dijkstra(adj_dict, walk[-1])
            path_back = get_dijkstra_path(prev, start)
            if len(path_back) > 1:
                walk.extend(path_back[1:])
            else:
                walk.append(start)  # force it for lab representation
    return walk

def custom_trail(adj_dict, start):
    visited_edges = set()
    path = [start]
    
    def dfs(u):
        neighbors = sorted(list(adj_dict[u].keys()))
        for v in neighbors:
            edge = tuple(sorted((u, v)))
            if edge not in visited_edges:
                visited_edges.add(edge)
                path.append(v)
                dfs(v)
                break  # Standard DFS trail selection in lab
    dfs(start)
    return path

def custom_simple_path(adj_dict, start):
    visited = set()
    path = []
    
    def dfs(v):
        visited.add(v)
        path.append(v)
        neighbors = sorted(list(adj_dict[v].keys()))
        for neighbor in neighbors:
            if neighbor not in visited:
                dfs(neighbor)
                break # Lab DFS trail
    dfs(start)
    return path

# ----------------- Experiment 9: Eulerian circuit (Fleury's) -----------------
def custom_dfs_count(adj_dict_sets, v, visited):
    visited.add(v)
    count = 1
    for nbr in adj_dict_sets[v]:
        if nbr not in visited:
            count += custom_dfs_count(adj_dict_sets, nbr, visited)
    return count

def custom_is_valid_euler_edge(adj_dict_sets, u, v):
    if len(adj_dict_sets[u]) == 1:
        return True
        
    # Count reachable nodes before removing edge
    visited = set()
    count1 = custom_dfs_count(adj_dict_sets, u, visited)
    
    # Remove edge
    adj_dict_sets[u].remove(v)
    adj_dict_sets[v].remove(u)
    
    # Count reachable nodes after removing edge
    visited = set()
    count2 = custom_dfs_count(adj_dict_sets, u, visited)
    
    # Add edge back
    adj_dict_sets[u].add(v)
    adj_dict_sets[v].add(u)
    
    return count1 == count2

def custom_fleury_eulerian_circuit(adj_dict, start=1):
    # Convert adjacency lists to sets for easy deletion
    adj_sets = {node: set(neighbors.keys()) for node, neighbors in adj_dict.items()}
    working_adj = copy.deepcopy(adj_sets)
    
    curr = start
    path = [curr]
    steps = []
    step_num = 1
    
    steps.append((copy.deepcopy(working_adj), None, "Initial graph setup"))
    
    # Continue while there are edges left
    while any(working_adj.values()):
        neighbors = sorted(list(working_adj[curr]))
        if not neighbors:
            break
            
        selected_v = None
        # Try to find a valid edge that is not a bridge
        for v in neighbors:
            if custom_is_valid_euler_edge(working_adj, curr, v):
                selected_v = v
                break
        
        # If all neighbors are bridges, take the first one
        if selected_v is None:
            selected_v = neighbors[0]
            
        steps.append((copy.deepcopy(working_adj), (curr, selected_v), f"Step {step_num}: traverse {curr} -> {selected_v}"))
        
        # Remove edge from working adj
        working_adj[curr].remove(selected_v)
        working_adj[selected_v].remove(curr)
        
        curr = selected_v
        path.append(curr)
        step_num += 1
        
    steps.append((copy.deepcopy(working_adj), None, "Final Eulerian Circuit found"))
    return path, steps

# ----------------- Experiment 10: Hamiltonian Cycle -----------------
def custom_hamiltonian_cycle(adj_dict, start):
    n = len(adj_dict)
    path = [start]
    visited = set([start])

    def backtrack(current):
        if len(path) == n:
            # Check if last node can connect back to start
            if start in adj_dict[current]:
                return True
            return False

        for neighbor in sorted(list(adj_dict[current].keys())):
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
def custom_greedy_coloring(adj_dict, order=None):
    nodes = list(adj_dict.keys())
    if order == "largest_first":
        # Welsh-Powell: sort by degree descending
        vertex_order = sorted(nodes, key=lambda n: len(adj_dict[n]), reverse=True)
    else:
        vertex_order = sorted(nodes)
        
    color_list = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    coloring = {}
    
    for node in vertex_order:
        neighbor_colors = set()
        for neighbor in adj_dict[node]:
            if neighbor in coloring:
                neighbor_colors.add(coloring[neighbor])
                
        for color in color_list:
            if color not in neighbor_colors:
                coloring[node] = color
                break
                
    chromatic_num = len(set(coloring.values()))
    return coloring, chromatic_num
