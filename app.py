import streamlit as st
import json
import matplotlib.pyplot as plt
import networkx as nx
import numpy as np
import math
import copy
import base64
import os

# Import custom cothe
import style_utils
import custom_graph as cg
import networkx_graph as nxg

# Setup page config
st.set_page_config(
    page_title="CMP Graph Theory and Combinatorics Laboratory",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Inject retro CSS style
style_utils.inject_retro_css()

# Helper to load logo as base64
def get_logo_base64():
    logo_path = os.path.join(os.path.dirname(__file__), "gce_logo.jpeg")
    if os.path.exists(logo_path):
        with open(logo_path, "rb") as f:
            data = f.read()
        return base64.b64encode(data).decode()
    return None

logo_b64 = get_logo_base64()
logo_html = ""
if logo_b64:
    logo_html = f'<img src="data:image/jpeg;base64,{logo_b64}" style="height:80px; width:80px; object-fit:contain; background:white; border-radius:4px; padding:4px; margin-right:18px; vertical-align:middle;"/>'

# Header
st.markdown(f'''
<div class="retro-header" style="display:flex; align-items:center; justify-content:center; flex-direction:column; padding:14px 20px;">
    <div style="display:flex; align-items:center; justify-content:center; margin-bottom:4px;">
        {logo_html}
        <div style="text-align:left;">
            <div style="font-family:'Press Start 2P',monospace; font-size:18px; color:#BCE7F7; text-shadow:3px 3px 0px #051430; letter-spacing:1px;">GOA COLLEGE OF ENGINEERING</div>
            <div style="font-family:'VT323',monospace; font-size:20px; color:#BCE7F7; margin-top:2px;">CMP-225 &ndash; Graph Theory and Combinatorics Laboratory</div>
            <div style="font-family:'VT323',monospace; font-size:14px; color:#8fc8e8; margin-top:2px; letter-spacing:1px;">Academic Year 2025&ndash;2026</div>
        </div>
    </div>
</div>
''', unsafe_allow_html=True)

# List of Experiments and their details
experiments = {
    "Experiment 1": {
        "title": "Experiment 1: To implement basic graphs such as Complete Graph, Cycle Graph, Path Graph and Complete Bipartite Graph.",
        "aim": "To implement basic graphs such as Complete Graph, Cycle Graph, Path Graph and Complete Bipartite Graph.",
        "desc": "Generates standard graph structures given user dimensions."
    },
    "Experiment 2": {
        "title": "Experiment 2: To implement graph isomorphism verification in order to compare structural equivalence of the 2 graphs.",
        "aim": "To implement graph isomorphism verification in order to compare structural equivalence of the 2 graphs.",
        "desc": "Checks if two graphs are isomorphic by comparing orders, sizes, sorted degree sequences, cycles by length, and computing bijection mapping."
    },
    "Experiment 3": {
        "title": "Experiment 3: To implement generation of various subgraphs such as induced subgraphs, spanning subgraphs and edge deleted subgraphs.",
        "aim": "To implement generation of various subgraphs such as induced subgraphs, spanning subgraphs and edge deleted subgraphs.",
        "desc": "Extracts induced (node subset), spanning (edge subset with all nodes), and edge deleted subgraphs from a base graph."
    },
    "Experiment 4": {
        "title": "Experiment 4: To determine and construct a graph corresponding to a given degree sequence and verify whether the sequence is graphical.",
        "aim": "To determine and construct a graph corresponding to a given degree sequence and verify whether the sequence is graphical.",
        "desc": "Applies Havel-Hakimi theorem step-by-step to reduce a degree sequence and construct the corresponding graph if valid."
    },
    "Experiment 5": {
        "title": "Experiment 5: Convert the original graph into its line graph, where each edge of the original graph becomes a vertex in the new graph, and adjacency is defined by shared endpoints in the original graph.",
        "aim": "Convert the original graph into its line graph, where each edge of the original graph becomes a vertex in the new graph, and adjacency is defined by shared endpoints in the original graph.",
        "desc": "Transforms edges of the original graph to nodes in the line graph, connecting them if they share a common vertex."
    },
    "Experiment 6": {
        "title": "Experiment 6: To implement finding the minimum spanning tree for a given graph using Kruskal's algorithm, ensuring all vertices are connected with the minimum possible total edge weight and without forming cycles.",
        "aim": "To implement finding the minimum spanning tree for a given graph using Kruskal's algorithm, ensuring all vertices are connected with the minimum possible total edge weight and without forming cycles.",
        "desc": "Processes edges by ascending weight, adding to the spanning tree if it doesn't form a cycle (using disjoint union-find component tracking)."
    },
    "Experiment 7": {
        "title": "Experiment 7: To implement shortest path algorithm in order to compute the shortest path from the source vertex to all the other vertices in a weighted graph.",
        "aim": "To implement shortest path algorithm in order to compute the shortest path from the source vertex to all the other vertices in a weighted graph.",
        "desc": "Finds the shortest distance and paths from a single source node to all other nodes in a weighted graph."
    },
    "Experiment 8": {
        "title": "Experiment 8: To implement generation of closed walks, trails and path in a connected graph.",
        "aim": "To implement generation of closed walks, trails and path in a connected graph.",
        "desc": "Generates closed walks (vertices/edges can repeat), trails (only vertices can repeat, edges distinct), and simple paths (no vertex repeats) in a connected graph."
    },
    "Experiment 9": {
        "title": "Experiment 9: To implement an algorithm that checks for the existence of an eulerian circuit and construct a circuit that traverses every edge exactly once.",
        "aim": "To implement an algorithm that checks for the existence of an eulerian circuit and construct a circuit that traverses every edge exactly once.",
        "desc": "Verifies Eulerian connectivity and degree constraints, then constructs the circuit using Fleury's bridge-avoiding algorithm."
    },
    "Experiment 10": {
        "title": "Experiment 10: To implement a method that determines whether a graph contains a Hamiltonian circuit, that is a cycle that visits every vertex exactly once.",
        "aim": "To implement a method that determines whether a graph contains a Hamiltonian circuit, that is a cycle that visits every vertex exactly once.",
        "desc": "Uses DFS backtracking search to find a cycle visiting all vertices exactly once and returning to the start."
    },
    "Experiment 11": {
        "title": "Experiment 11: To implement a greedy graph colouring algorithm that assigns colours to the vertices such that no two adjacent vertices share the same colour with minimal chromatic number.",
        "aim": "To implement a greedy graph colouring algorithm that assigns colours to the vertices such that no two adjacent vertices share the same colour with minimal chromatic number.",
        "desc": "Colors vertices sequentially with the smallest available color (e.g. Welsh-Powell using degree-descending ordering) and applies it to a 4x4 Sudoku graph."
    }
}

# Load cached parsed document data
@st.cache_data
def load_parsed_data():
    json_path = os.path.join(os.path.dirname(__file__), "parsed_experiment_data.json")
    if os.path.exists(json_path):
        with open(json_path, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}

parsed_data = load_parsed_data()

if "selected_expt" not in st.session_state:
    st.session_state.selected_expt = "Experiment 1"

# --- Professional HTML Navigation Bar ---
# Build navbar HTML with 11 experiment buttons
nav_items = ""
for i in range(1, 12):
    expt_name = f"Experiment {i}"
    is_active = (st.session_state.selected_expt == expt_name)
    active_class = " active" if is_active else ""
    nav_items += f'<a class="retro-nav-item{active_class}" id="nav-btn-{i}" onclick="window.location.href=\'?expt={i}\'">EX{i}</a>'

st.markdown(f'''
<div class="retro-navbar">
    {nav_items}
</div>
''', unsafe_allow_html=True)

# Handle query param for navigation
try:
    qp = st.query_params
    if "expt" in qp:
        expt_num = int(qp["expt"])
        if 1 <= expt_num <= 11:
            st.session_state.selected_expt = f"Experiment {expt_num}"
except Exception:
    pass

# Streamlit buttons for actual navigation (hidden visually, triggered by HTML onclick)
cols = st.columns(11)
for i in range(1, 12):
    expt_name = f"Experiment {i}"
    is_active = (st.session_state.selected_expt == expt_name)
    btn_type = "primary" if is_active else "secondary"
    if cols[i-1].button(f"EX{i}", key=f"nav_expt_{i}", type=btn_type, use_container_width=True):
        st.session_state.selected_expt = expt_name
        st.rerun()

# Set selected experiment keys directly from session state
selected_expt_key = st.session_state.selected_expt
expt_info = experiments[selected_expt_key]

# Execution mode selector in the main page (inline engine bar)
col_mode_label, col_mode_options = st.columns([3, 4])
with col_mode_label:
    st.markdown('<div class="retro-engine-label" style="margin-top:8px;">⚙ EXECUTION ENGINE:</div>', unsafe_allow_html=True)
with col_mode_options:
    mode = st.radio(
        "Algorithm Engine",
        ["Without NetworkX", "With NetworkX"],
        index=0,
        horizontal=True,
        label_visibility="collapsed"
    )
use_nx = "With NetworkX" in mode

# Show Selected Experiment Title
st.markdown(f'<div class="retro-title">{expt_info["title"]}</div>', unsafe_allow_html=True)

# Load document data for selected experiment
expt_doc = parsed_data.get(st.session_state.selected_expt, {})

# Create tabs
tabs = st.tabs(["Theory & Conclusion", "Interactive App", "Code & Output"])

# Render Tab 0: Theory & Conclusion
with tabs[0]:
    st.markdown('<div class="retro-box">', unsafe_allow_html=True)
    st.markdown('<div class="retro-subtitle">AIM</div>', unsafe_allow_html=True)
    st.write(expt_doc.get("aim", expt_info["desc"]))
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="retro-box">', unsafe_allow_html=True)
    st.markdown('<div class="retro-subtitle">THEORY</div>', unsafe_allow_html=True)
    st.write(expt_doc.get("theory", "Theory not available."))
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="retro-box">', unsafe_allow_html=True)
    st.markdown('<div class="retro-subtitle">CONCLUSION</div>', unsafe_allow_html=True)
    st.write(expt_doc.get("conclusion", "Conclusion not available."))
    st.markdown('</div>', unsafe_allow_html=True)

# Helper function to plot graphs nicely in retro theme
def draw_matplotlib_graph(G, title="Graph Display", pos=None, node_colors=None, edge_colors=None, edge_labels=None, highlighted_edges=None):
    fig, ax = plt.subplots(figsize=(6, 5))
    fig.patch.set_facecolor('#1B4A82')
    ax.set_facecolor('#1B4A82')
    
    if pos is None:
        pos = nx.circular_layout(G)
        
    if node_colors is None:
        node_colors = '#4688C4'
    elif isinstance(node_colors, dict):
        node_colors = [node_colors.get(n, '#4688C4') for n in G.nodes()]
        
    if edge_colors is None:
        edge_colors = '#BCE7F7'
        
    # Draw nodes
    nx.draw_networkx_nodes(
        G, pos,
        node_color=node_colors,
        node_size=600,
        edgecolors='#BCE7F7',
        linewidths=2,
        ax=ax
    )
    
    # Draw node labels
    nx.draw_networkx_labels(
        G, pos,
        font_family='monospace',
        font_color='#0F2854',
        font_weight='bold',
        font_size=12,
        ax=ax
    )
    
    # Draw normal edges
    if highlighted_edges:
        normal_edges = [e for e in G.edges() if tuple(sorted(e)) not in highlighted_edges and (e[1], e[0]) not in highlighted_edges]
        nx.draw_networkx_edges(G, pos, edgelist=normal_edges, edge_color=edge_colors, width=2, ax=ax)
        nx.draw_networkx_edges(G, pos, edgelist=list(highlighted_edges), edge_color='red', width=4, ax=ax)
    else:
        nx.draw_networkx_edges(G, pos, edge_color=edge_colors, width=2, ax=ax)
        
    # Draw edge labels if any
    if edge_labels:
        nx.draw_networkx_edge_labels(
            G, pos,
            edge_labels=edge_labels,
            font_family='monospace',
            font_size=9,
            font_color='#BCE7F7',
            bbox=dict(facecolor='#0F2854', edgecolor='#4688C4', boxstyle='square,pad=0.2'),
            ax=ax
        )
        
    ax.set_title(title, fontfamily='monospace', color='#BCE7F7', fontsize=14, fontweight='bold')
    ax.axis('off')
    plt.tight_layout()
    return fig

with tabs[1]:
    # ----------------- Experiment 1 -----------------
    if selected_expt_key == "Experiment 1":
        col1, col2 = st.columns([1, 2])
        with col1:
            st.markdown('<div class="retro-accent-box">', unsafe_allow_html=True)
            st.markdown('<div class="retro-subtitle">GRAPH SELECTOR</div>', unsafe_allow_html=True)
            g_type = st.selectbox("Graph Type", ["Complete Graph (K_n)", "Cycle Graph (C_n)", "Path Graph (P_n)", "Complete Bipartite (K_r,s)"])

            if g_type == "Complete Bipartite (K_r,s)":
                r_val = st.number_input("Partition Size r", min_value=1, max_value=10, value=3)
                s_val = st.number_input("Partition Size s", min_value=1, max_value=10, value=3)
            else:
                n_val = st.number_input("Number of Vertices (n)", min_value=1, max_value=15, value=5)
            st.markdown('</div>', unsafe_allow_html=True)

        with col2:
            st.markdown('<div class="retro-accent-box">', unsafe_allow_html=True)
            st.markdown('<div class="retro-subtitle">VISUALIZATION</div>', unsafe_allow_html=True)

            # Build graph
            if use_nx:
                if g_type == "Complete Graph (K_n)":
                    G = nxg.nx_create_complete(n_val)
                    title = f"Complete Graph K_{n_val} (NetworkX)"
                elif g_type == "Cycle Graph (C_n)":
                    G = nxg.nx_create_cycle(n_val)
                    title = f"Cycle Graph C_{n_val} (NetworkX)"
                elif g_type == "Path Graph (P_n)":
                    G = nxg.nx_create_path(n_val)
                    title = f"Path Graph P_{n_val} (NetworkX)"
                else:
                    G = nxg.nx_create_bipartite(r_val, s_val)
                    title = f"Bipartite Graph K_{r_val},{s_val} (NetworkX)"
            else:
                # Custom Graph Computation
                G_custom = cg.CustomGraph()
                if g_type == "Complete Graph (K_n)":
                    for i in range(n_val):
                        for j in range(i+1, n_val):
                            G_custom.add_edge(i, j)
                    title = f"Complete Graph K_{n_val} (Custom)"
                elif g_type == "Cycle Graph (C_n)":
                    if n_val > 1:
                        for i in range(n_val):
                            G_custom.add_edge(i, (i + 1) % n_val)
                    else:
                        G_custom.add_node(0)
                    title = f"Cycle Graph C_{n_val} (Custom)"
                elif g_type == "Path Graph (P_n)":
                    for i in range(n_val - 1):
                        G_custom.add_edge(i, i + 1)
                    if n_val == 1:
                        G_custom.add_node(0)
                    title = f"Path Graph P_{n_val} (Custom)"
                else:
                    # Bipartite
                    # Partition 1: 0 to r-1. Partition 2: r to r+s-1.
                    for i in range(r_val):
                        for j in range(r_val, r_val + s_val):
                            G_custom.add_edge(i, j)
                    title = f"Bipartite Graph K_{r_val},{s_val} (Custom)"

                # Convert to NX representation for drawing
                G = nx.Graph()
                G.add_nodes_from(G_custom.nodes())
                G.add_edges_from(G_custom.edges())

            # Draw graph
            pos = None
            if g_type == "Complete Bipartite (K_r,s)":
                # Draw in two layers
                pos = {}
                if use_nx:
                    left_nodes, right_nodes = nx.bipartite.sets(G)
                    left_nodes = sorted(list(left_nodes))
                    right_nodes = sorted(list(right_nodes))
                else:
                    left_nodes = list(range(r_val))
                    right_nodes = list(range(r_val, r_val + s_val))

                for idx, node in enumerate(left_nodes):
                    pos[node] = (0, idx - len(left_nodes)/2)
                for idx, node in enumerate(right_nodes):
                    pos[node] = (1, idx - len(right_nodes)/2)

            fig = draw_matplotlib_graph(G, title=title, pos=pos)
            st.pyplot(fig)

            # Details log
            st.markdown("**Graph Details:**")
            st.code(f"Nodes: {list(G.nodes())}\nEdges: {list(G.edges())}")
            st.markdown('</div>', unsafe_allow_html=True)

    # ----------------- Experiment 2 -----------------
    elif selected_expt_key == "Experiment 2":
        st.markdown('<div class="retro-accent-box">', unsafe_allow_html=True)
        st.markdown('<div class="retro-subtitle">GRAPH INPUT MODE</div>', unsafe_allow_html=True)
        input_mode_2 = st.radio("Input Mode", ["Lab Preset Cases", "Custom Graphs (Enter Any Graph)"], horizontal=True, key="exp2_mode")
        st.markdown('</div>', unsafe_allow_html=True)

        if input_mode_2 == "Lab Preset Cases":
            st.markdown('<div class="retro-accent-box">', unsafe_allow_html=True)
            case = st.selectbox("Compare Structurally", ["Lab Case: Graph A & Graph B (Different)", "Lab Case: Graph A & Graph C (Isomorphic)"])
            st.markdown('</div>', unsafe_allow_html=True)

            # Graph A (Lab Hypercube-like 8-node)
            edges_A = [
                ('a','b'), ('b','c'), ('c','d'), ('d','a'),
                ('a','e'), ('b','f'), ('c','g'), ('d','h'),
                ('e','f'), ('f','g'), ('g','h'), ('h','e')
            ]
            # Graph B
            edges_B = [
                ('v','y'), ('v','x'), ('v','w'),
                ('u','y'), ('u','x'), ('u','w'),
                ('t','z'), ('t','y'), ('t','w'),
                ('s','z'), ('s','y'), ('s','x'),
                ('z','v')
            ]
            # Graph C
            outer_nodes = ['θ','α','β','γ','δ','ε','ζ','η']
            edges_C = [(outer_nodes[i], outer_nodes[(i+1) % len(outer_nodes)]) for i in range(len(outer_nodes))]

            G1_nx = nx.Graph()
            G1_nx.add_edges_from(edges_A)

            G2_nx = nx.Graph()
            if "Graph A & Graph B" in case:
                G2_nx.add_edges_from(edges_B)
                title2 = "Graph B"
                pos2_dict = {
                    's': (0, 0), 'w': (4, 0),
                    't': (0, 1), 'x': (4, 1),
                    'v': (0, 2), 'y': (4, 2),
                    'u': (0, 3), 'z': (4, 3)
                }
            else:
                G2_nx.add_edges_from(edges_C)
                title2 = "Graph C (Isomorphic to A)"
                pos2_dict = {}
                for i, node in enumerate(outer_nodes):
                    angle = 2 * math.pi * i / len(outer_nodes)
                    pos2_dict[node] = (2 * math.cos(angle), 2 * math.sin(angle))

            pos1_dict = {
                'a': (-2, -2), 'b': (2, -2),
                'c': (2, 2), 'd': (-2, 2),
                'e': (-1, -1), 'f': (1, -1),
                'g': (1, 1), 'h': (-1, 1)
            }
            title1 = "Graph A"
        else:
            # Custom graph input
            st.markdown('<div class="retro-accent-box">', unsafe_allow_html=True)
            st.markdown('<div class="retro-subtitle">GRAPH 1 (CUSTOM INPUT)</div>', unsafe_allow_html=True)
            st.write("Enter edges as: node1-node2, one per line (e.g. a-b)")
            g1_input = st.text_area("Graph 1 Edges", "a-b\nb-c\nc-d\nd-a", height=120, key="g1_edges")
            st.markdown('</div>', unsafe_allow_html=True)

            st.markdown('<div class="retro-accent-box">', unsafe_allow_html=True)
            st.markdown('<div class="retro-subtitle">GRAPH 2 (CUSTOM INPUT)</div>', unsafe_allow_html=True)
            st.write("Enter edges as: node1-node2, one per line (e.g. 1-2)")
            g2_input = st.text_area("Graph 2 Edges", "1-2\n2-3\n3-4\n4-1", height=120, key="g2_edges")
            st.markdown('</div>', unsafe_allow_html=True)

            def parse_edges(text):
                edges = []
                for line in text.strip().splitlines():
                    line = line.strip()
                    if not line:
                        continue
                    if '-' in line:
                        parts = line.split('-', 1)
                        edges.append((parts[0].strip(), parts[1].strip()))
                return edges

            parsed_g1 = parse_edges(g1_input)
            parsed_g2 = parse_edges(g2_input)
            G1_nx = nx.Graph()
            G1_nx.add_edges_from(parsed_g1)
            G2_nx = nx.Graph()
            G2_nx.add_edges_from(parsed_g2)
            pos1_dict = None
            pos2_dict = None
            title1 = "Custom Graph 1"
            title2 = "Custom Graph 2"

        # Run check
        if use_nx:
            is_iso, bijection = nxg.nx_check_isomorphism(G1_nx, G2_nx)
            engine_str = "NetworkX Engine"
        else:
            adj1 = {node: list(G1_nx.neighbors(node)) for node in G1_nx.nodes()}
            adj2 = {node: list(G2_nx.neighbors(node)) for node in G2_nx.nodes()}
            is_iso = cg.custom_isomorphism(adj1, adj2)
            bijection = cg.custom_show_bijection(adj1, adj2) if is_iso else None
            engine_str = "Custom Algorithm Engine (No NetworkX)"

        col1, col2 = st.columns(2)
        with col1:
            st.markdown('<div class="retro-accent-box">', unsafe_allow_html=True)
            fig1 = draw_matplotlib_graph(G1_nx, title=title1, pos=pos1_dict, node_colors='#4688C4')
            st.pyplot(fig1)
            st.markdown('</div>', unsafe_allow_html=True)

        with col2:
            st.markdown('<div class="retro-accent-box">', unsafe_allow_html=True)
            node_cols = None
            if is_iso and bijection:
                colors_list = ['#4688C4', '#BCE7F7', '#FF6B6B', '#4D96FF', '#6BCB77', '#FFD93D', '#B39DDB', '#FF8A08']
                mapping_color = {}
                for idx, n1 in enumerate(sorted(G1_nx.nodes())):
                    c = colors_list[idx % len(colors_list)]
                    mapped = bijection[n1]
                    mapping_color[mapped] = c
                node_cols = mapping_color
            fig2 = draw_matplotlib_graph(G2_nx, title=title2, pos=pos2_dict or None, node_colors=node_cols)
            st.pyplot(fig2)
            st.markdown('</div>', unsafe_allow_html=True)

        # Result Log
        st.markdown('<div class="retro-accent-box">', unsafe_allow_html=True)
        st.markdown(f'<div class="retro-subtitle">RESULTS ({engine_str})</div>', unsafe_allow_html=True)
        if is_iso:
            st.success("Graphs are Isomorphic! Structural equivalence verified.")
            st.write("**Bijection Map (Graph 1 -> Graph 2):**")
            st.code(str(bijection))
        else:
            st.error("Graphs are NOT Isomorphic (Structural invariants do not match).")
        st.markdown('</div>', unsafe_allow_html=True)

    # ----------------- Experiment 3 -----------------
    elif selected_expt_key == "Experiment 3":
        # Default Lab Graph
        edges_default = [
            ('V1','V2'), ('V2','V3'), ('V3','V4'), ('V4','V5'),
            ('V5','V6'), ('V6','V7'), ('V7','V8'), ('V8','V1'),
            ('V1','V5'), ('V2','V6'), ('V3','V7'), ('V4','V8'),
            ('V1','V3'), ('V1','V7'), ('V2','V4'), ('V2','V8'),
            ('V3','V5'), ('V4','V6'), ('V5','V7'), ('V6','V8')
        ]
        G_base = nx.Graph()
        G_base.add_edges_from(edges_default)
        pos_base = nx.circular_layout(G_base)

        col1, col2 = st.columns([1, 2])
        with col1:
            st.markdown('<div class="retro-accent-box">', unsafe_allow_html=True)
            st.markdown('<div class="retro-subtitle">SUBGRAPH SELECTOR</div>', unsafe_allow_html=True)
            sub_mode = st.radio("Generate Type", ["Induced Subgraph (Nodes)", "Spanning Subgraph (Edges)", "Edge-Induced Subgraph", "Edge-Deleted Subgraph"])

            all_nodes = sorted(list(G_base.nodes()))
            all_edges = sorted(list(G_base.edges()))
            all_edges_str = [f"{u}-{v}" for u, v in all_edges]

            if sub_mode == "Induced Subgraph (Nodes)":
                selected_nodes = st.multiselect("Select Vertices to Keep", all_nodes, default=['V1', 'V2', 'V3'])
            elif sub_mode == "Spanning Subgraph (Edges)":
                selected_edges_str = st.multiselect("Select Edges to Keep", all_edges_str, default=all_edges_str[:7])
                selected_edges = [tuple(e.split('-')) for e in selected_edges_str]
            elif sub_mode == "Edge-Induced Subgraph":
                selected_edges_str = st.multiselect("Select Edges", all_edges_str, default=[all_edges_str[12], all_edges_str[9], all_edges_str[11]])
                selected_edges = [tuple(e.split('-')) for e in selected_edges_str]
            else: # Edge deleted
                del_edges_str = st.multiselect("Select Edges to Delete", all_edges_str, default=[all_edges_str[0], all_edges_str[4]])
                del_edges = [tuple(e.split('-')) for e in del_edges_str]

            st.markdown('</div>', unsafe_allow_html=True)

        with col2:
            st.markdown('<div class="retro-accent-box">', unsafe_allow_html=True)
            st.markdown('<div class="retro-subtitle">SUBGRAPH VISUALIZATION</div>', unsafe_allow_html=True)

            if use_nx:
                # NetworkX subgraph generation
                if sub_mode == "Induced Subgraph (Nodes)":
                    G_sub = G_base.subgraph(selected_nodes).copy()
                    title = "Induced Subgraph (NetworkX)"
                elif sub_mode == "Spanning Subgraph (Edges)":
                    G_sub = nx.Graph()
                    G_sub.add_nodes_from(G_base.nodes())
                    G_sub.add_edges_from(selected_edges)
                    title = "Spanning Subgraph (NetworkX)"
                elif sub_mode == "Edge-Induced Subgraph":
                    G_sub = G_base.edge_subgraph(selected_edges).copy()
                    title = "Edge-Induced Subgraph (NetworkX)"
                else:
                    G_sub = G_base.copy()
                    G_sub.remove_edges_from(del_edges)
                    title = "Edge-Deleted Subgraph (NetworkX)"
            else:
                # Custom Manual subgraph logic
                if sub_mode == "Induced Subgraph (Nodes)":
                    G_sub = nx.Graph()
                    G_sub.add_nodes_from(selected_nodes)
                    # Keep edges between kept nodes
                    for u, v in G_base.edges():
                        if u in selected_nodes and v in selected_nodes:
                            G_sub.add_edge(u, v)
                    title = "Induced Subgraph (Custom)"
                elif sub_mode == "Spanning Subgraph (Edges)":
                    G_sub = nx.Graph()
                    G_sub.add_nodes_from(G_base.nodes()) # Keep all nodes
                    for u, v in selected_edges:
                        G_sub.add_edge(u, v)
                    title = "Spanning Subgraph (Custom)"
                elif sub_mode == "Edge-Induced Subgraph":
                    G_sub = nx.Graph()
                    for u, v in selected_edges:
                        G_sub.add_edge(u, v)
                    title = "Edge-Induced Subgraph (Custom)"
                else:
                    G_sub = nx.Graph()
                    G_sub.add_nodes_from(G_base.nodes())
                    del_set = set(tuple(sorted(e)) for e in del_edges)
                    for u, v in G_base.edges():
                        if tuple(sorted((u, v))) not in del_set:
                            G_sub.add_edge(u, v)
                    title = "Edge-Deleted Subgraph (Custom)"

            # Draw side-by-side (Original vs Subgraph)
            fig_sub = draw_matplotlib_graph(G_sub, title=title, pos=pos_base)
            st.pyplot(fig_sub)

            st.markdown("**Subgraph Structure:**")
            st.code(f"Nodes: {list(G_sub.nodes())}\nEdges: {list(G_sub.edges())}")
            st.markdown('</div>', unsafe_allow_html=True)

    # ----------------- Experiment 4 -----------------
    elif selected_expt_key == "Experiment 4":
        col1, col2 = st.columns([1, 2])
        with col1:
            st.markdown('<div class="retro-accent-box">', unsafe_allow_html=True)
            st.markdown('<div class="retro-subtitle">INPUT SEQUENCE</div>', unsafe_allow_html=True)
            seq_str = st.text_input("Degree Sequence (comma-separated)", "5, 5, 4, 3, 2, 2, 2, 1")
            try:
                seq = [int(x.strip()) for x in seq_str.split(",")]
            except Exception:
                seq = []
                st.error("Invalid sequence format!")
            st.markdown('</div>', unsafe_allow_html=True)

        with col2:
            st.markdown('<div class="retro-accent-box">', unsafe_allow_html=True)
            st.markdown('<div class="retro-subtitle">HAVEL-HAKIMI EXECUTION</div>', unsafe_allow_html=True)

            if not seq:
                st.warning("Please enter a valid sequence.")
            else:
                # Let's run check
                st.write(f"Sequence: `{seq}` (Sum: {sum(seq)})")

                # Check even sum first
                if not cg.is_even_degree_sequence(seq):
                    st.error("Sum of degrees is Odd -> Handshaking Lemma violated (Not Graphical!)")
                else:
                    # Perform Havel-Hakimi step-by-step
                    import string
                    labels = list(string.ascii_uppercase[:len(seq)])

                    is_graphical, steps = cg.havel_hakimi_steps(seq, labels)

                    # Render steps log
                    st.write("**Havel-Hakimi Reduction Steps:**")
                    for s_num, current_seq, status, adj, desc in steps:
                        seq_format = ", ".join(f"[{node}:{d}]" for node, d in current_seq) if current_seq else "Empty"
                        st.write(f"* **Step {s_num}:** {desc}")
                        if current_seq:
                            st.code(f"Remaining Sequence: {seq_format}")

                    if is_graphical:
                        st.success("The degree sequence is a valid Graphical Sequence!")

                        # Graph representation
                        # Fetch final adjacency from steps
                        final_adj = steps[-1][3]
                        G_constructed = nx.Graph()
                        for node in final_adj:
                            G_constructed.add_node(node)
                            for neighbor in final_adj[node]:
                                G_constructed.add_edge(node, neighbor)

                        fig_hh = draw_matplotlib_graph(G_constructed, title="Realized Graph (Havel-Hakimi)")
                        st.pyplot(fig_hh)
                    else:
                        st.error("The degree sequence is NOT a graphical sequence.")
            st.markdown('</div>', unsafe_allow_html=True)

    # ----------------- Experiment 5 -----------------
    elif selected_expt_key == "Experiment 5":
        col1, col2 = st.columns([1, 2])
        with col1:
            st.markdown('<div class="retro-accent-box">', unsafe_allow_html=True)
            st.markdown('<div class="retro-subtitle">ADJACENCY MATRIX</div>', unsafe_allow_html=True)
            n_vertices = st.number_input("Nodes N", min_value=2, max_value=8, value=4)

            # Matrix Text Area
            default_matrix = "0 1 1 0\n1 0 1 1\n1 1 0 1\n0 1 1 0"
            matrix_input = st.text_area("Write Adjacency Matrix Rows", default_matrix, height=150)

            # Parse Matrix
            try:
                adj_matrix = []
                for row in matrix_input.strip().split("\n"):
                    adj_matrix.append(list(map(int, row.split())))
                adj_matrix = np.array(adj_matrix)
                if adj_matrix.shape != (n_vertices, n_vertices):
                    st.error("Matrix dimension doesn't match Nodes count!")
                    valid_matrix = False
                else:
                    valid_matrix = True
            except Exception:
                valid_matrix = False
                st.error("Invalid matrix parsing!")
            st.markdown('</div>', unsafe_allow_html=True)

        with col2:
            if valid_matrix:
                # Build original graph
                G_orig = nx.Graph()
                for i in range(n_vertices):
                    for j in range(i+1, n_vertices):
                        if adj_matrix[i][j] == 1:
                            G_orig.add_edge(f"v{i+1}", f"v{j+1}")

                st.markdown('<div class="retro-accent-box">', unsafe_allow_html=True)
                st.markdown('<div class="retro-subtitle">CONVERSION</div>', unsafe_allow_html=True)

                if use_nx:
                    # NetworkX line graph converter
                    G_line = nxg.nx_line_graph(G_orig)
                    title_line = "Line Graph (NetworkX)"
                else:
                    # Custom line graph construction
                    G_line = nx.Graph()
                    edges_list = list(G_orig.edges())

                    # Add nodes (represented as strings e.g. "v1-v2")
                    for e in edges_list:
                        G_line.add_node(f"{e[0]}-{e[1]}")

                    # Add edges if edges share common vertex
                    for i in range(len(edges_list)):
                        for j in range(i+1, len(edges_list)):
                            e1 = edges_list[i]
                            e2 = edges_list[j]
                            if set(e1) & set(e2):
                                G_line.add_edge(f"{e1[0]}-{e1[1]}", f"{e2[0]}-{e2[1]}")
                    title_line = "Line Graph (Custom)"

                # Render both graphs
                col_g1, col_g2 = st.columns(2)
                with col_g1:
                    fig_orig = draw_matplotlib_graph(G_orig, title="Original Graph", node_colors='#4688C4')
                    st.pyplot(fig_orig)
                with col_g2:
                    # Line Graph node label format
                    fig_line = draw_matplotlib_graph(G_line, title=title_line, node_colors='#BCE7F7')
                    st.pyplot(fig_line)

                st.write("**Line Graph Nodes Mapping:**")
                st.write(f"The original graph has {len(G_orig.edges())} edges which become the {len(G_line.nodes())} vertices of the line graph.")
                st.code(f"Line Graph Nodes: {list(G_line.nodes())}\nLine Graph Edges: {list(G_line.edges())}")
                st.markdown('</div>', unsafe_allow_html=True)

    # ----------------- Experiment 6 -----------------
    elif selected_expt_key == "Experiment 6":
        # Lab 7-node Weighted Graph edges
        edges_kruskal = [
            ('A', 'B', 4), ('A', 'D', 5), ('A', 'C', 6),
            ('B', 'C', 1), ('C', 'D', 2), ('B', 'E', 7),
            ('D', 'F', 5), ('C', 'E', 5), ('C', 'F', 4),
            ('E', 'F', 1), ('E', 'G', 6), ('F', 'G', 8)
        ]
        nodes_kruskal = ['A', 'B', 'C', 'D', 'E', 'F', 'G']

        # Custom layout pos for Kruskal Graph
        pos_kruskal = {
            'A': (0, 2),
            'B': (2, 2),
            'C': (1, 1),
            'D': (0, 0),
            'E': (2, 0),
            'F': (1, -1),
            'G': (1, -2)
        }

        G_k = nx.Graph()
        for u, v, w in edges_kruskal:
            G_k.add_edge(u, v, weight=w)

        st.markdown('<div class="retro-accent-box">', unsafe_allow_html=True)
        st.markdown('<div class="retro-subtitle">AIM DATA SET</div>', unsafe_allow_html=True)
        st.write("Using the lab's weighted graph of 7 vertices and 12 weighted edges.")
        st.markdown('</div>', unsafe_allow_html=True)

        if use_nx:
            mst_graph, total_w, steps = nxg.nx_kruskal(G_k)
            engine_str = "NetworkX Engine"
        else:
            mst_edges, total_w, steps = cg.custom_kruskal(nodes_kruskal, edges_kruskal)
            engine_str = "Custom Kruskal Engine"

        # Steps Slider
        st.markdown('<div class="retro-accent-box">', unsafe_allow_html=True)
        st.markdown(f'<div class="retro-subtitle">KRUSKAL\'S STEPS ({engine_str})</div>', unsafe_allow_html=True)

        step_idx = st.slider("Select Spanning Step (Kruskal Progress)", 1, len(steps), len(steps))

        step_data = steps[step_idx - 1]
        edge_chosen, current_mst, prev_w, total_now, desc = step_data

        # Render Step Graph
        G_mst = nx.Graph()
        G_mst.add_nodes_from(nodes_kruskal)
        for u, v, w in current_mst:
            G_mst.add_edge(u, v, weight=w)

        # Get edge labels for weights
        edge_w_labels = {(u, v): d['weight'] for u, v, d in G_k.edges(data=True)}

        highlighted = set()
        for u, v, w in current_mst:
            highlighted.add(tuple(sorted((u, v))))

        fig_mst = draw_matplotlib_graph(
            G_k, 
            title=f"Kruskal Step {step_idx}: Adding {edge_chosen[0]}-{edge_chosen[1]} (w={edge_chosen[2]})", 
            pos=pos_kruskal,
            edge_labels=edge_w_labels,
            highlighted_edges=highlighted
        )
        st.pyplot(fig_mst)

        st.info(f"**Step Details:** {desc}\n\n**Current MST Total Weight:** {total_now}")
        st.markdown('</div>', unsafe_allow_html=True)

    # ----------------- Experiment 7 -----------------
    elif selected_expt_key == "Experiment 7":
        # Lab 8-node weighted edges
        edges_dijkstra = [
            ('v1','v5',3), ('v1','v3',14), ('v1','v2',15),
            ('v5','v3',9), ('v5','v6',15),
            ('v3','v6',8), ('v3','v4',6),
            ('v6','v4',9), ('v6','v7',8),
            ('v4','v7',3), ('v4','v8',9), ('v4','v2',2),
            ('v7','v8',2),
            ('v2','v8',17)
        ]
        nodes_dijkstra = ['v1', 'v2', 'v3', 'v4', 'v5', 'v6', 'v7', 'v8']
        pos_dijkstra = {
            'v5': (0, 2),
            'v1': (2, 3),
            'v2': (4, 2),
            'v6': (0, 1),
            'v3': (2, 1.5),
            'v4': (4, 1),
            'v7': (2, 0),
            'v8': (5.5, 0.5)
        }

        G_d = nx.Graph()
        for u, v, w in edges_dijkstra:
            G_d.add_edge(u, v, weight=w)

        col1, col2 = st.columns([1, 2])
        with col1:
            st.markdown('<div class="retro-accent-box">', unsafe_allow_html=True)
            st.markdown('<div class="retro-subtitle">DIJKSTRA OPTIONS</div>', unsafe_allow_html=True)
            source = st.selectbox("Source Vertex", nodes_dijkstra, index=0)
            target = st.selectbox("Target Vertex", nodes_dijkstra, index=7)
            st.markdown('</div>', unsafe_allow_html=True)

        with col2:
            st.markdown('<div class="retro-accent-box">', unsafe_allow_html=True)
            st.markdown('<div class="retro-subtitle">SHORTEST PATH RESULTS</div>', unsafe_allow_html=True)

            if use_nx:
                distances, paths = nxg.nx_dijkstra(G_d, source)
                path = paths[target]
                engine_str = "NetworkX Engine"
            else:
                # Custom Dijkstra computation
                adj_dijkstra = {}
                for u in nodes_dijkstra:
                    adj_dijkstra[u] = {}
                for u, v, w in edges_dijkstra:
                    adj_dijkstra[u][v] = w
                    adj_dijkstra[v][u] = w

                distances, previous = cg.custom_dijkstra(adj_dijkstra, source)
                path = cg.get_dijkstra_path(previous, target)
                engine_str = "Custom Dijkstra Engine"

            st.write(f"Shortest path from **{source}** to **{target}** is: `{path}`")
            st.write(f"Path Distance: **{distances[target]}**")

            # Highlighting path
            path_edges = set()
            if len(path) > 1:
                for i in range(len(path)-1):
                    path_edges.add(tuple(sorted((path[i], path[i+1]))))

            edge_w_labels = {(u, v): d['weight'] for u, v, d in G_d.edges(data=True)}

            fig_d = draw_matplotlib_graph(
                G_d, 
                title=f"Dijkstra Shortest Path ({source} to {target})", 
                pos=pos_dijkstra,
                edge_labels=edge_w_labels,
                highlighted_edges=path_edges
            )
            st.pyplot(fig_d)

            # Distances list
            st.write("**Distances to all nodes from source:**")
            dist_tbl = "| Node | Shortest Distance | Path |\n| --- | --- | --- |\n"
            for node in sorted(nodes_dijkstra):
                if use_nx:
                    node_path = paths[node]
                else:
                    node_path = cg.get_dijkstra_path(previous, node)
                dist_tbl += f"| {node} | {distances[node]} | {' -> '.join(node_path)} |\n"
            st.markdown(dist_tbl)
            st.markdown('</div>', unsafe_allow_html=True)

    # ----------------- Experiment 8 -----------------
    elif selected_expt_key == "Experiment 8":
        # Lab Graph datasets
        edges_a = [
            (1,2), (1,6), (1,5),
            (2,6), (2,4),
            (3,4), (3,6),
            (4,5), (4,6),
            (5,6)
        ]
        edges_b = [
            (1,2), (1,4),
            (2,3), (2,6), (2,5),
            (3,4),
            (4,5), (4,6)
        ]

        col1, col2 = st.columns([1, 2])
        with col1:
            st.markdown('<div class="retro-accent-box">', unsafe_allow_html=True)
            st.markdown('<div class="retro-subtitle">SELECT CONNECTED GRAPH</div>', unsafe_allow_html=True)
            g_choice = st.radio("Choose Graph Structure", ["Graph A (Eulerian Component)", "Graph B (Eulerian Path Component)"])
            start_node = st.selectbox("Start Node", [1, 2, 3, 4, 5, 6], index=0)
            walk_len = st.slider("Closed Walk Length", 3, 10, 6)
            st.markdown('</div>', unsafe_allow_html=True)

        with col2:
            st.markdown('<div class="retro-accent-box">', unsafe_allow_html=True)
            st.markdown('<div class="retro-subtitle">WALKS, TRAILS, AND PATHS</div>', unsafe_allow_html=True)

            G = nx.Graph()
            if "Graph A" in g_choice:
                G.add_edges_from(edges_a)
            else:
                G.add_edges_from(edges_b)

            # Run algorithms
            if use_nx:
                c_walk = nxg.nx_closed_walk(G, start_node, walk_len)
                c_trail = nxg.nx_trail(G, start_node)
                c_path = nxg.nx_simple_path(G, start_node)
                engine_str = "NetworkX Wrapper"
            else:
                # Custom
                adj_dict = {node: {nbr: 1 for nbr in G.neighbors(node)} for node in G.nodes()}
                c_walk = cg.custom_closed_walk(adj_dict, start_node, walk_len)
                c_trail = cg.custom_trail(adj_dict, start_node)
                c_path = cg.custom_simple_path(adj_dict, start_node)
                engine_str = "Custom DFS Walk Engine"

            st.write(f"**Execution Mode:** `{engine_str}`")

            # Display sequences
            st.write(f"**Closed Walk** of length {walk_len} starting at {start_node}:")
            st.code(" -> ".join(map(str, c_walk)))

            st.write(f"**Trail** (Distinct Edges) starting at {start_node}:")
            st.code(" -> ".join(map(str, c_trail)))

            st.write(f"**Path** (Distinct Vertices) starting at {start_node}:")
            st.code(" -> ".join(map(str, c_path)))

            # Highlight walk on Graph drawing
            fig_walk = draw_matplotlib_graph(G, title=f"{g_choice} Walk Traversal")
            st.pyplot(fig_walk)
            st.markdown('</div>', unsafe_allow_html=True)

    # ----------------- Experiment 9 -----------------
    elif selected_expt_key == "Experiment 9":
        # Eulerian graph sets
        edges_a = [
            (1,2), (1,6), (1,5),
            (2,6), (2,4),
            (3,4), (3,6),
            (4,5), (4,6),
            (5,6)
        ]
        edges_b = [
            (1,2), (1,4),
            (2,3), (2,6), (2,5),
            (3,4),
            (4,5), (4,6)
        ]

        st.markdown('<div class="retro-accent-box">', unsafe_allow_html=True)
        st.markdown('<div class="retro-subtitle">GRAPH INPUT MODE</div>', unsafe_allow_html=True)
        input_mode_9 = st.radio("Input Mode", ["Lab Preset Cases", "Custom Graph (Enter Any Graph)"], horizontal=True, key="exp9_mode")
        st.markdown('</div>', unsafe_allow_html=True)

        G_e = nx.Graph()
        if input_mode_9 == "Lab Preset Cases":
            st.markdown('<div class="retro-accent-box">', unsafe_allow_html=True)
            g_euler_choice = st.radio("Choose Graph", ["Graph (a) - Non Eulerian", "Graph (b) - Eulerian Cycle Available"])
            st.markdown('</div>', unsafe_allow_html=True)
            if "Graph (a)" in g_euler_choice:
                G_e.add_edges_from(edges_a)
            else:
                G_e.add_edges_from(edges_b)
        else:
            st.markdown('<div class="retro-accent-box">', unsafe_allow_html=True)
            st.markdown('<div class="retro-subtitle">CUSTOM GRAPH INPUT</div>', unsafe_allow_html=True)
            st.write("Enter edges as: node1-node2, one per line (use integers for nodes, e.g. 1-2)")
            custom_euler_input = st.text_area(
                "Graph Edges",
                "1-2\n2-3\n3-4\n4-5\n5-6\n6-1\n1-3\n2-4\n3-5\n4-6\n5-1\n6-2",
                height=150,
                key="euler_edges"
            )
            st.markdown('</div>', unsafe_allow_html=True)
            def parse_int_edges(text):
                edges = []
                for line in text.strip().splitlines():
                    line = line.strip()
                    if not line:
                        continue
                    if '-' in line:
                        parts = line.split('-', 1)
                        try:
                            edges.append((int(parts[0].strip()), int(parts[1].strip())))
                        except ValueError:
                            edges.append((parts[0].strip(), parts[1].strip()))
                return edges
            G_e.add_edges_from(parse_int_edges(custom_euler_input))
            g_euler_choice = "Custom Graph"

        st.markdown('<div class="retro-accent-box">', unsafe_allow_html=True)
        st.markdown('<div class="retro-subtitle">EULERIAN ANALYSIS</div>', unsafe_allow_html=True)

        # Run analysis
        if use_nx:
            is_euler, has_path, circuit = nxg.nx_eulerian_circuit(G_e)
            engine_str = "NetworkX APIs"
            steps_info = None
        else:
            # Custom Fleury's logic
            adj_dict = {node: {nbr: 1 for nbr in G_e.neighbors(node)} for node in G_e.nodes()}
            odd_nodes = [v for v in adj_dict if len(adj_dict[v]) % 2 != 0]
            is_euler = len(odd_nodes) == 0
            has_path = len(odd_nodes) == 2
            circuit = []
            steps_info = []
            if is_euler:
                circuit, steps_info = cg.custom_fleury_eulerian_circuit(adj_dict, start=1)
            engine_str = "Custom Fleury's Bridge Check Engine"

        st.write(f"Degrees of vertices: `{ {v: G_e.degree(v) for v in sorted(G_e.nodes())} }`")

        if is_euler:
            st.success("Eulerian Circuit Exists! (All vertices have even degrees)")
            if not use_nx and steps_info:
                st.write("**Fleury's Traversal Steps:**")
                step_cols = st.columns(3)
                # Show up to first 6 steps in grid
                for idx, (curr_adj, edge_traversed, desc) in enumerate(steps_info[:6]):
                    col_i = step_cols[idx % 3]
                    with col_i:
                        st.write(f"**{desc}**")
                        G_step = nx.Graph()
                        G_step.add_nodes_from(G_e.nodes())
                        for u in curr_adj:
                            for v in curr_adj[u]:
                                G_step.add_edge(u, v)
                        fig_s = draw_matplotlib_graph(G_step, title=f"Step {idx}", node_colors='#4688C4')
                        st.pyplot(fig_s)

                st.write(f"**Final Eulerian Cycle:**")
                st.code(" -> ".join(map(str, circuit)))

                # Format requested by lab
                lab_format = "W_8 = {" + " ".join(f"{circuit[i]} e{i+1}" for i in range(len(circuit)-1)) + f" {circuit[-1]} " + "}"
                st.code(lab_format)
            else:
                st.write(f"**Eulerian Circuit Sequence:**")
                st.code(" -> ".join(map(str, circuit)))
        elif has_path:
            st.warning("Eulerian Path Exists! (Exactly two vertices have odd degrees)")
            st.code(" -> ".join(map(str, circuit)))
        else:
            st.error("No Eulerian Path or Cycle (Odd degrees present!)")

        fig_e = draw_matplotlib_graph(G_e, title=g_euler_choice)
        st.pyplot(fig_e)
        st.markdown('</div>', unsafe_allow_html=True)

    # ----------------- Experiment 10 -----------------
    elif selected_expt_key == "Experiment 10":
        # Lab Hamiltonian cases
        edges_A = [
            (1,2),(1,5),(1,6),
            (2,4),(2,6),
            (3,4),(3,6),
            (4,5),(4,6),
            (5,6)
        ]
        edges_B = [
            (1,2),(1,4),
            (2,3),(2,5),(2,6),
            (3,4),
            (4,5),(4,6),
        ]

        st.markdown('<div class="retro-accent-box">', unsafe_allow_html=True)
        st.markdown('<div class="retro-subtitle">GRAPH INPUT MODE</div>', unsafe_allow_html=True)
        input_mode_10 = st.radio("Input Mode", ["Lab Preset Cases", "Custom Graph (Enter Any Graph)"], horizontal=True, key="exp10_mode")
        st.markdown('</div>', unsafe_allow_html=True)

        G_h = nx.Graph()
        pos_ham = None
        if input_mode_10 == "Lab Preset Cases":
            st.markdown('<div class="retro-accent-box">', unsafe_allow_html=True)
            g_ham_choice = st.radio("Choose Graph", ["Graph A - Hamiltonian Cycle Exists", "Graph B - No Hamiltonian Cycle"])
            st.markdown('</div>', unsafe_allow_html=True)
            if "Graph A" in g_ham_choice:
                G_h.add_edges_from(edges_A)
            else:
                G_h.add_edges_from(edges_B)
            pos_ham = {
                1: (0, 3),
                2: (2.5, 2),
                3: (2.5, 0),
                4: (0, -1),
                5: (-2, 0),
                6: (-2, 2)
            }
        else:
            st.markdown('<div class="retro-accent-box">', unsafe_allow_html=True)
            st.markdown('<div class="retro-subtitle">CUSTOM GRAPH INPUT</div>', unsafe_allow_html=True)
            st.write("Enter edges as: node1-node2, one per line (use integers for nodes, e.g. 1-2)")
            custom_ham_input = st.text_area(
                "Graph Edges",
                "1-2\n1-5\n1-6\n2-4\n2-6\n3-4\n3-6\n4-5\n4-6\n5-6",
                height=150,
                key="ham_edges"
            )
            st.markdown('</div>', unsafe_allow_html=True)
            def parse_int_edges_ham(text):
                edges = []
                for line in text.strip().splitlines():
                    line = line.strip()
                    if not line:
                        continue
                    if '-' in line:
                        parts = line.split('-', 1)
                        try:
                            edges.append((int(parts[0].strip()), int(parts[1].strip())))
                        except ValueError:
                            edges.append((parts[0].strip(), parts[1].strip()))
                return edges
            G_h.add_edges_from(parse_int_edges_ham(custom_ham_input))
            g_ham_choice = "Custom Graph"
            pos_ham = None

        st.markdown('<div class="retro-accent-box">', unsafe_allow_html=True)
        st.markdown('<div class="retro-subtitle">HAMILTONIAN RESOLUTION</div>', unsafe_allow_html=True)

        # Determine start node dynamically
        ham_nodes = sorted(G_h.nodes())
        start_ham = ham_nodes[0] if ham_nodes else 1

        # Run solver
        if use_nx:
            # NetworkX-wrapped custom solver
            cycle = nxg.nx_hamiltonian_cycle(G_h, start=start_ham)
            engine_str = "NetworkX Wrapped DFS Solver"
        else:
            # Custom solver
            adj_dict = {node: {nbr: 1 for nbr in G_h.neighbors(node)} for node in G_h.nodes()}
            cycle = cg.custom_hamiltonian_cycle(adj_dict, start=start_ham)
            engine_str = "Custom Backtracking Solver"

        st.write(f"**Solver Engine:** `{engine_str}`")

        if cycle:
            st.success("Hamiltonian Circuit Found! Visits all nodes exactly once.")
            st.code(" -> ".join(map(str, cycle)))

            highlighted = set()
            for i in range(len(cycle)-1):
                highlighted.add(tuple(sorted((cycle[i], cycle[i+1]))))

            fig_h = draw_matplotlib_graph(G_h, title="Hamiltonian Cycle Highlighted", pos=pos_ham, highlighted_edges=highlighted)
            st.pyplot(fig_h)
        else:
            st.error("No Hamiltonian Cycle Exists in this Graph.")
            fig_h = draw_matplotlib_graph(G_h, title="No Hamiltonian Cycle", pos=pos_ham)
            st.pyplot(fig_h)

        st.markdown('</div>', unsafe_allow_html=True)

    # ----------------- Experiment 11 -----------------
    elif selected_expt_key == "Experiment 11":
        # Lab default Graph Coloring edges
        edges_coloring = [
            (1,2), (1,4), (1,5), (1,6), (1,8),
            (2,3), (2,5), (2,6), (2,7),
            (3,4), (3,6), (3,7), (3,8),
            (4,5), (4,7), (4,8),
            (5,6), (5,8),
            (6,7),
            (7,8)
        ]
        G_col = nx.Graph()
        G_col.add_edges_from(edges_coloring)

        col1, col2 = st.columns([1, 2])
        with col1:
            st.markdown('<div class="retro-accent-box">', unsafe_allow_html=True)
            st.markdown('<div class="retro-subtitle">COLORING SCENARIOS</div>', unsafe_allow_html=True)
            task_mode = st.radio("Task Mode", ["Greedy Vertex Coloring", "Sudoku Vertex Coloring (4x4)"])
            st.markdown('</div>', unsafe_allow_html=True)

        with col2:
            st.markdown('<div class="retro-accent-box">', unsafe_allow_html=True)

            if task_mode == "Greedy Vertex Coloring":
                st.markdown('<div class="retro-subtitle">GREEDY VERTEX COLORING</div>', unsafe_allow_html=True)

                # Run coloring
                if use_nx:
                    coloring, chromatic_num = nxg.nx_greedy_coloring(G_col, strategy="largest_first")
                    engine_str = "NetworkX greedy_color (largest_first)"
                else:
                    # Custom Welsh-Powell
                    adj_dict = {node: list(G_col.neighbors(node)) for node in G_col.nodes()}
                    coloring, chromatic_num = cg.custom_greedy_coloring(adj_dict, order="largest_first")
                    engine_str = "Custom Welsh-Powell (largest-first)"

                st.write(f"**Coloring Engine:** `{engine_str}`")
                st.write(f"**Chromatic Number (Colors used):** `{chromatic_num}`")

                # Assign colors for drawing
                color_pal = {
                    0: '#FF6B6B', 1: '#4D96FF', 2: '#6BCB77', 3: '#FFD93D',
                    4: '#B39DDB', 5: '#FF8A08', 6: '#FFC4C4', 7: '#120E43'
                }
                node_colors = {n: color_pal.get(coloring[n], '#4688C4') for n in G_col.nodes()}

                # Log mapping
                st.markdown("**Vertex Color Mapping:**")
                color_map_str = "\n".join(f"* Vertex {node}: Color {coloring[node]}" for node in sorted(G_col.nodes()))
                st.markdown(color_map_str)

                fig_col = draw_matplotlib_graph(G_col, title="Greedy Graph Coloring", node_colors=node_colors)
                st.pyplot(fig_col)

            else:
                # Sudoku
                st.markdown('<div class="retro-subtitle">4x4 SUDOKU SOLVER (GRAPH COLORING)</div>', unsafe_allow_html=True)
                st.write("Solving a 4x4 Sudoku using vertex coloring. Adjacency is defined by shared rows, columns, and 2x2 grid boxes.")

                # Allow custom Sudoku matrix input
                st.markdown("**Enter your 4x4 Sudoku puzzle (use 0 for empty cells):**")
                default_sudoku = "0 0 0 2\n2 0 0 0\n0 0 2 0\n0 0 0 0"
                sudoku_input = st.text_area("4x4 Sudoku Matrix (space-separated rows)", default_sudoku, height=110, key="sudoku_matrix")

                # Parse user input
                clues = {}
                parse_error = False
                try:
                    sudoku_rows = []
                    for row_line in sudoku_input.strip().splitlines():
                        vals = list(map(int, row_line.split()))
                        if len(vals) != 4:
                            raise ValueError("Each row must have exactly 4 values.")
                        sudoku_rows.append(vals)
                    if len(sudoku_rows) != 4:
                        raise ValueError("Must have exactly 4 rows.")
                    for r_idx, row_vals in enumerate(sudoku_rows):
                        for c_idx, val in enumerate(row_vals):
                            if val != 0:
                                clues[f"{r_idx+1}{c_idx+1}"] = val
                except Exception as e:
                    st.error(f"Invalid Sudoku input: {e}")
                    parse_error = True

                if not parse_error:
                    # Setup Sudoku graph
                    G_sudoku = nx.Graph()
                    vertices = [f"{r}{c}" for r in range(1, 5) for c in range(1, 5)]
                    G_sudoku.add_nodes_from(vertices)

                    for r1 in range(1, 5):
                        for c1 in range(1, 5):
                            v1 = f"{r1}{c1}"
                            for r2 in range(1, 5):
                                for c2 in range(1, 5):
                                    v2 = f"{r2}{c2}"
                                    if v1 != v2:
                                        same_row = (r1 == r2)
                                        same_col = (c1 == c2)
                                        same_box = ((r1-1)//2 == (r2-1)//2 and (c1-1)//2 == (c2-1)//2)
                                        if same_row or same_col or same_box:
                                            G_sudoku.add_edge(v1, v2)

                    # Solve using backtracking to guarantee a valid Sudoku solution
                    def sudoku_is_valid(sol, node, color):
                        for nbr in G_sudoku.neighbors(node):
                            if sol.get(nbr) == color:
                                return False
                        return True

                    def sudoku_backtrack(sol, remaining):
                        if not remaining:
                            return True
                        node = remaining[0]
                        for color in [1, 2, 3, 4]:
                            if sudoku_is_valid(sol, node, color):
                                sol[node] = color
                                if sudoku_backtrack(sol, remaining[1:]):
                                    return True
                                del sol[node]
                        return False

                    solution = copy.deepcopy(clues)
                    remaining_nodes = [v for v in sorted(vertices) if v not in solution]
                    solvable = sudoku_backtrack(solution, remaining_nodes)

                    if not solvable:
                        st.error("No valid Sudoku solution found for this puzzle! Please check your clues.")
                    else:
                        # Render Sudoku Board
                        st.write("**Solved Sudoku Grid:**")
                        grid_html = '<table style="border:4px solid #BCE7F7; font-family:\'Press Start 2P\'; text-align:center; font-size:16px; background-color:#1B4A82; color:#BCE7F7;">'
                        for r in range(1, 5):
                            grid_html += '<tr>'
                            for c in range(1, 5):
                                val = solution.get(f"{r}{c}", "?")
                                is_clue = f"{r}{c}" in clues
                                cell_style = "border:2px solid #4688C4; width:45px; height:45px;"
                                if is_clue:
                                    cell_style += "color:#FFD93D; background-color:#0F2854;"
                                grid_html += f'<td style="{cell_style}">{val}</td>'
                            grid_html += '</tr>'
                        grid_html += '</table>'
                        st.markdown(grid_html, unsafe_allow_html=True)

                        st.markdown("<br/>", unsafe_allow_html=True)
                        # Draw Sudoku Graph Coloring with arcs
                        color_pal = {1: '#FF6B6B', 2: '#4D96FF', 3: '#6BCB77', 4: '#FFD93D'}
                        node_colors_sudoku = {n: color_pal.get(solution.get(n, 0), '#4688C4') for n in G_sudoku.nodes()}

                        pos_sudoku = {}
                        for r in range(1, 5):
                            for c in range(1, 5):
                                pos_sudoku[f"{r}{c}"] = (c, 5 - r)

                        fig_sudoku, ax_sudoku = plt.subplots(figsize=(8, 7))
                        fig_sudoku.patch.set_facecolor('#1B4A82')
                        ax_sudoku.set_facecolor('#1B4A82')

                        node_color_list = [node_colors_sudoku.get(n, '#4688C4') for n in G_sudoku.nodes()]

                        # Draw arcs (curved edges) for Sudoku graph
                        nx.draw_networkx_edges(
                            G_sudoku, pos_sudoku,
                            edge_color='#4688C4',
                            width=1.0,
                            alpha=0.5,
                            ax=ax_sudoku,
                            connectionstyle='arc3,rad=0.2'
                        )
                        nx.draw_networkx_nodes(
                            G_sudoku, pos_sudoku,
                            node_color=node_color_list,
                            node_size=700,
                            edgecolors='#BCE7F7',
                            linewidths=2,
                            ax=ax_sudoku
                        )
                        nx.draw_networkx_labels(
                            G_sudoku, pos_sudoku,
                            font_family='monospace',
                            font_color='#0F2854',
                            font_weight='bold',
                            font_size=10,
                            ax=ax_sudoku
                        )
                        ax_sudoku.set_title("Sudoku Graph Coloring Map (with Arcs)", fontfamily='monospace', color='#BCE7F7', fontsize=13, fontweight='bold')
                        ax_sudoku.axis('off')
                        plt.tight_layout()
                        st.pyplot(fig_sudoku)

            st.markdown('</div>', unsafe_allow_html=True)

# Render Tab 2: Code & Output
with tabs[2]:
    st.markdown('<div class="retro-box">', unsafe_allow_html=True)
    st.markdown('<div class="retro-subtitle">SOURCE CODE</div>', unsafe_allow_html=True)
    
    code_with_nx = expt_doc.get("code_with_nx", "")
    code_without_nx = expt_doc.get("code_without_nx", "")
    
    if code_with_nx and code_without_nx:
        st.markdown(f"**Execution Mode:** `{mode}`")
        with st.expander("Python Code (With NetworkX)", expanded=use_nx):
            st.code(code_with_nx, language="python")
        with st.expander("Python Code (Without NetworkX)", expanded=not use_nx):
            st.code(code_without_nx, language="python")
    elif code_with_nx:
        st.code(code_with_nx, language="python")
    elif code_without_nx:
        st.code(code_without_nx, language="python")
    else:
        st.write("Source code not found.")
        
    st.markdown('</div>', unsafe_allow_html=True)
    
    # ── OUTPUT SECTION ──────────────────────────────────────────────────────────
    st.markdown('<div class="retro-box">', unsafe_allow_html=True)
    st.markdown('<div class="retro-subtitle">PROGRAM OUTPUT</div>', unsafe_allow_html=True)
    st.markdown(f"**Engine:** `{mode}`")

    # ── Experiment 1 ──────────────────────────────────────────────────────────
    if selected_expt_key == "Experiment 1":
        if g_type == "Complete Bipartite (K_r,s)":
            _out_nodes = list(range(r_val + s_val))
            _out_edges = [(i, j) for i in range(r_val) for j in range(r_val, r_val + s_val)]
            _out_title = f"Complete Bipartite K_{r_val},{s_val}"
        else:
            _G_out = (nx.complete_graph(n_val) if g_type == "Complete Graph (K_n)" else
                      nx.cycle_graph(n_val)    if g_type == "Cycle Graph (C_n)"    else
                      nx.path_graph(n_val))
            _out_nodes = list(_G_out.nodes())
            _out_edges = list(_G_out.edges())
            _out_title = g_type.split("(")[0].strip()
        st.code(
            f"Graph Type  : {_out_title}\n"
            f"Nodes       : {_out_nodes}\n"
            f"Edges       : {_out_edges}\n"
            f"Order (|V|) : {len(_out_nodes)}\n"
            f"Size  (|E|) : {len(_out_edges)}"
        )
        st.pyplot(fig)

    # ── Experiment 2 ──────────────────────────────────────────────────────────
    elif selected_expt_key == "Experiment 2":
        st.write(f"**Graph 1 nodes:** `{list(G1_nx.nodes())}`")
        st.write(f"**Graph 2 nodes:** `{list(G2_nx.nodes())}`")
        st.write(f"**Graph 1 degree sequence:** `{sorted([d for _, d in G1_nx.degree()], reverse=True)}`")
        st.write(f"**Graph 2 degree sequence:** `{sorted([d for _, d in G2_nx.degree()], reverse=True)}`")
        _c1, _c2 = st.columns(2)
        with _c1:
            st.pyplot(fig1)
        with _c2:
            st.pyplot(fig2)
        if is_iso:
            st.success("✅ Graphs ARE Isomorphic")
            st.code(f"Bijection map:\n{bijection}")
        else:
            st.error("❌ Graphs are NOT Isomorphic")

    # ── Experiment 3 ──────────────────────────────────────────────────────────
    elif selected_expt_key == "Experiment 3":
        st.write(f"**Base graph:** {len(G_base.nodes())} nodes, {len(G_base.edges())} edges")
        st.write(f"**Subgraph type:** `{sub_mode}`")
        st.code(
            f"Subgraph Nodes : {list(G_sub.nodes())}\n"
            f"Subgraph Edges : {list(G_sub.edges())}\n"
            f"|V_sub|        : {len(G_sub.nodes())}\n"
            f"|E_sub|        : {len(G_sub.edges())}"
        )
        st.pyplot(fig_sub)

    # ── Experiment 4 ──────────────────────────────────────────────────────────
    elif selected_expt_key == "Experiment 4":
        if seq:
            st.write(f"**Input sequence:** `{seq}`  |  Sum = {sum(seq)}")
            if not cg.is_even_degree_sequence(seq):
                st.error("Sum of degrees is ODD → Handshaking Lemma violated (NOT Graphical)")
            else:
                import string as _string
                _labels = list(_string.ascii_uppercase[:len(seq)])
                _is_g, _steps = cg.havel_hakimi_steps(seq, _labels)
                _lines = []
                for s_num, current_seq, status, adj, desc in _steps:
                    seq_fmt = ", ".join(f"[{node}:{d}]" for node, d in current_seq) if current_seq else "Empty"
                    _lines.append(f"Step {s_num}: {desc}")
                    if current_seq:
                        _lines.append(f"  Remaining: {seq_fmt}")
                st.code("\n".join(_lines))
                if _is_g:
                    st.success("✅ Degree sequence IS graphical")
                    st.pyplot(fig_hh)
                else:
                    st.error("❌ Degree sequence is NOT graphical")

    # ── Experiment 5 ──────────────────────────────────────────────────────────
    elif selected_expt_key == "Experiment 5":
        if valid_matrix:
            st.write(f"**Original graph:** {len(G_orig.nodes())} nodes, {len(G_orig.edges())} edges")
            st.code(
                f"Original Edges    : {list(G_orig.edges())}\n"
                f"Line Graph Nodes  : {list(G_line.nodes())}\n"
                f"Line Graph Edges  : {list(G_line.edges())}\n"
                f"|V(L(G))|         : {len(G_line.nodes())}\n"
                f"|E(L(G))|         : {len(G_line.edges())}"
            )
            _oc1, _oc2 = st.columns(2)
            with _oc1:
                st.pyplot(fig_orig)
            with _oc2:
                st.pyplot(fig_line)

    # ── Experiment 6 ──────────────────────────────────────────────────────────
    elif selected_expt_key == "Experiment 6":
        _edge_c, _cur_mst, _, _tot_now, _desc = steps[step_idx - 1]
        st.code(
            f"Step {step_idx}: {_desc}\n"
            f"Edge added   : {_edge_c[0]}-{_edge_c[1]} (weight={_edge_c[2]})\n"
            f"MST so far   : {[(u, v, w) for u, v, w in _cur_mst]}\n"
            f"Weight so far: {_tot_now}\n"
            f"Final MST wt : {total_w}"
        )
        st.pyplot(fig_mst)

    # ── Experiment 7 ──────────────────────────────────────────────────────────
    elif selected_expt_key == "Experiment 7":
        st.write(f"**Source:** `{source}`  →  **Target:** `{target}`")
        st.write(f"**Shortest path:** `{path}`  |  **Distance:** `{distances[target]}`")
        _dist_lines = ["Node | Shortest Distance | Path", "-" * 52]
        for _node in sorted(nodes_dijkstra):
            _np = paths[_node] if use_nx else cg.get_dijkstra_path(previous, _node)
            _dist_lines.append(f"{_node:4s} | {str(distances[_node]):17s} | {' -> '.join(_np)}")
        st.code("\n".join(_dist_lines))
        st.pyplot(fig_d)

    # ── Experiment 8 ──────────────────────────────────────────────────────────
    elif selected_expt_key == "Experiment 8":
        st.write(f"**Graph:** `{g_choice}`  |  **Start node:** `{start_node}`")
        st.code(
            f"Closed Walk (len={walk_len}): {' -> '.join(map(str, c_walk))}\n"
            f"Trail (distinct edges)      : {' -> '.join(map(str, c_trail))}\n"
            f"Path  (distinct vertices)   : {' -> '.join(map(str, c_path))}"
        )
        st.pyplot(fig_walk)

    # ── Experiment 9 ──────────────────────────────────────────────────────────
    elif selected_expt_key == "Experiment 9":
        _deg_str = str({v: G_e.degree(v) for v in sorted(G_e.nodes())})
        st.write(f"**Vertex degrees:** `{_deg_str}`")
        if is_euler:
            st.success("✅ Eulerian Circuit Exists (all vertices have even degree)")
            st.code(f"Eulerian Circuit: {' -> '.join(map(str, circuit))}")
        elif has_path:
            st.warning("⚠️ Eulerian Path Exists (exactly 2 odd-degree vertices)")
            st.code(f"Eulerian Path: {' -> '.join(map(str, circuit))}")
        else:
            st.error("❌ No Eulerian Path or Circuit (more than 2 odd-degree vertices)")
        st.pyplot(fig_e)

    # ── Experiment 10 ─────────────────────────────────────────────────────────
    elif selected_expt_key == "Experiment 10":
        if cycle:
            st.success("✅ Hamiltonian Circuit Found — visits all nodes exactly once")
            st.code(f"Hamiltonian Cycle: {' -> '.join(map(str, cycle))}")
        else:
            st.error("❌ No Hamiltonian Cycle exists in this graph")
        st.pyplot(fig_h)

    # ── Experiment 11 ─────────────────────────────────────────────────────────
    elif selected_expt_key == "Experiment 11":
        if task_mode == "Greedy Vertex Coloring":
            st.write(f"**Chromatic number (colors used):** `{chromatic_num}`")
            _col_lines = ["Vertex | Color", "-" * 20]
            for _node in sorted(G_col.nodes()):
                _col_lines.append(f"  {_node:4}  |  {coloring[_node]}")
            st.code("\n".join(_col_lines))
            st.pyplot(fig_col)
        else:
            if not parse_error and solvable:
                st.success("✅ Sudoku solved via graph coloring (backtracking)")
                _grid_lines = []
                for r in range(1, 5):
                    _grid_lines.append(" | ".join(str(solution.get(f"{r}{c}", "?")) for c in range(1, 5)))
                st.code("\n".join(_grid_lines))
                st.pyplot(fig_sudoku)
            elif parse_error:
                st.error("Invalid Sudoku input — cannot show output.")
            else:
                st.error("No valid Sudoku solution found for this puzzle.")

    st.markdown('</div>', unsafe_allow_html=True)

# Footer
aim_text = expt_info["aim"]
st.markdown(f"""
<div class="retro-footer">
    <table style="width: 100%; border: none; margin-bottom: 4px;">
        <tr>
            <td style="text-align: left; border: none; font-weight: bold;">Roll Number: 24B-CO-032</td>
            <td style="text-align: center; border: none; font-weight: bold;">Semester: IV</td>
            <td style="text-align: right; border: none; font-weight: bold;">Student Name: Malcolm Alfonso</td>
        </tr>
    </table>
    <div style="font-family:'VT323',monospace; font-size:13px; color:#8fc8e8; line-height:1.6; margin-top:4px;">
        Goa College of Engineering &nbsp;&bull;&nbsp; CMP-Graph Theory and Combinatorics Laboratory &nbsp;&bull;&nbsp; Academic Year 2025&ndash;2026
    </div>
</div>
""", unsafe_allow_html=True)
