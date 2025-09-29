import networkx as nx
import matplotlib.pyplot as plt

G = nx.DiGraph()

query = "Query q"
knowledge = ["k1 (true)", "k2 (false)", "k3 (true)", "k4 (irrelevant)"]

G.add_node(query, color='skyblue')
for k in knowledge:
    G.add_node(k, color='lightgreen' if "true" in k else 'lightcoral')

edges = [(query, "k1 (true)"), (query, "k2 (false)"), (query, "k3 (true)"), (query, "k4 (irrelevant)")]
G.add_edges_from(edges)

colors = [G.nodes[n]['color'] for n in G.nodes]

plt.figure(figsize=(8,6))
pos = nx.spring_layout(G, seed=42)
nx.draw(G, pos, with_labels=True, node_color=colors, node_size=2000, font_size=9, arrows=True)
plt.title("Definition 9: Ground Truth Mapping T(q)")
plt.show()
