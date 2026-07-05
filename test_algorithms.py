import custom_graph as cg
import networkx_graph as nxg
import networkx as nx

def test_isomorphism():
    # Setup isomorphic pair (Greek C8 and C8 standard)
    outer_nodes = ['θ','α','β','γ','δ','ε','ζ','η']
    adj_greek = {node: [] for node in outer_nodes}
    for i in range(len(outer_nodes)):
        u = outer_nodes[i]
        v = outer_nodes[(i+1) % len(outer_nodes)]
        adj_greek[u].append(v)
        adj_greek[v].append(u)
        
    adj_std = {i: [] for i in range(8)}
    for i in range(8):
        adj_std[i].append((i+1)%8)
        adj_std[(i+1)%8].append(i)
        
    is_iso = cg.custom_isomorphism(adj_greek, adj_std)
    bijection = cg.custom_show_bijection(adj_greek, adj_std)
    
    assert is_iso == True, "Isomorphism validation failed"
    assert bijection is not None, "Bijection mapping failed"
    print("Isomorphism tests: PASSED")

def test_havel_hakimi():
    seq = [5, 5, 4, 3, 2, 2, 2, 1]
    import string
    labels = list(string.ascii_lowercase[:len(seq)])
    is_graphical, steps = cg.havel_hakimi_steps(seq, labels)
    
    # Compare with networkx
    nx_graphical = nx.is_graphical(seq)
    
    assert is_graphical == nx_graphical, "Havel-Hakimi validation mismatch with NetworkX"
    print("Havel-Hakimi tests: PASSED")

def test_kruskal():
    edges = [
        ('A', 'B', 4), ('A', 'D', 5), ('A', 'C', 6),
        ('B', 'C', 1), ('C', 'D', 2), ('B', 'E', 7),
        ('D', 'F', 5), ('C', 'E', 5), ('C', 'F', 4),
        ('E', 'F', 1), ('E', 'G', 6), ('F', 'G', 8)
    ]
    nodes = ['A', 'B', 'C', 'D', 'E', 'F', 'G']
    mst_edges, total_w, steps = cg.custom_kruskal(nodes, edges)
    
    # NetworkX equivalent
    G = nx.Graph()
    G.add_weighted_edges_from(edges)
    mst_nx = nx.minimum_spanning_tree(G, algorithm='kruskal')
    nx_total_w = sum(d.get('weight', 1) for u, v, d in mst_nx.edges(data=True))
    
    assert total_w == nx_total_w, f"Kruskal MST weight mismatch: custom={total_w}, nx={nx_total_w}"
    print("Kruskal tests: PASSED")

def test_dijkstra():
    edges = [
        ('v1','v5',3), ('v1','v3',14), ('v1','v2',15),
        ('v5','v3',9), ('v5','v6',15),
        ('v3','v6',8), ('v3','v4',6),
        ('v6','v4',9), ('v6','v7',8),
        ('v4','v7',3), ('v4','v8',9), ('v4','v2',2),
        ('v7','v8',2),
        ('v2','v8',17)
    ]
    nodes = ['v1', 'v2', 'v3', 'v4', 'v5', 'v6', 'v7', 'v8']
    
    adj = {node: {} for node in nodes}
    for u, v, w in edges:
        adj[u][v] = w
        adj[v][u] = w
        
    distances, previous = cg.custom_dijkstra(adj, 'v1')
    
    # NetworkX equivalent
    G = nx.Graph()
    G.add_weighted_edges_from(edges)
    distances_nx = nx.single_source_dijkstra_path_length(G, 'v1')
    
    for node in nodes:
        assert distances[node] == distances_nx[node], f"Dijkstra distance mismatch at {node}"
        
    print("Dijkstra tests: PASSED")

def test_greedy_coloring():
    edges = [
        (1,2), (1,4), (1,5), (1,6), (1,8),
        (2,3), (2,5), (2,6), (2,7),
        (3,4), (3,6), (3,7), (3,8),
        (4,5), (4,7), (4,8),
        (5,6), (5,8),
        (6,7),
        (7,8)
    ]
    G = nx.Graph()
    G.add_edges_from(edges)
    adj = {node: list(G.neighbors(node)) for node in G.nodes()}
    
    coloring, chromatic_num = cg.custom_greedy_coloring(adj, order="largest_first")
    
    # Check valid coloring constraint (adjacent nodes different colors)
    for u, v in edges:
        assert coloring[u] != coloring[v], f"Coloring conflict between {u} and {v}"
        
    print("Greedy coloring tests: PASSED")

if __name__ == "__main__":
    print("Running Algorithm Tests...")
    test_isomorphism()
    test_havel_hakimi()
    test_kruskal()
    test_dijkstra()
    test_greedy_coloring()
    print("All Algorithm Tests Passed Successfully!")
