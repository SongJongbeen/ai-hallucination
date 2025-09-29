import matplotlib.pyplot as plt
import networkx as nx
import matplotlib.animation as animation

props = [
    "Truthfulness",
    "Information Conservation",
    "Relevant Knowledge Revelation",
    "Knowledge-Constrained Optimality"
]

G = nx.DiGraph()
G.add_nodes_from(props + ["Conflict"])
edges = [(p, "Conflict") for p in props]
G.add_edges_from(edges)

pos = nx.spring_layout(G, seed=42)
fig, ax = plt.subplots(figsize=(6, 6))

def update(frame):
    ax.clear()
    colors = ["lightblue" if node != "Conflict" else "salmon" for node in G.nodes()]
    nx.draw(G, pos, with_labels=True, node_size=2200, node_color=colors,
            font_size=9, font_weight="bold", arrows=True, ax=ax)
    ax.set_title(f"Unresolvable Tensions (Step {frame+1})", fontsize=12)

ani = animation.FuncAnimation(fig, update, frames=4, interval=1200, repeat=True)
plt.show()
