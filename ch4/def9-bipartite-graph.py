import networkx as nx
import matplotlib.pyplot as plt
import numpy as np

# 샘플 데이터 생성 - 키와 노드명을 일치시키기
queries = ['q1', 'q2', 'q3']
query_labels = ['q1: What is AI?', 'q2: How does ML work?', 'q3: What is deep learning?']
knowledge = ['k1', 'k2', 'k3', 'k4', 'k5']
knowledge_labels = ['k1: AI definition', 'k2: ML algorithms', 'k3: Neural networks', 
                   'k4: Deep architectures', 'k5: Training methods']

# Ground Truth Mapping T(q)
ground_truth = {
    'q1': ['k1', 'k2'],
    'q2': ['k2', 'k3', 'k5'], 
    'q3': ['k3', 'k4', 'k5']
}

# 이분 그래프 생성
G = nx.Graph()
G.add_nodes_from(queries, bipartite=0)
G.add_nodes_from(knowledge, bipartite=1)

# 매핑 관계 추가
for q, k_list in ground_truth.items():
    for k in k_list:
        G.add_edge(q, k)

# 위치 설정 - 더 간격을 넓게
pos = {}
pos.update({q: (0, i * 1.5) for i, q in enumerate(queries)})
pos.update({k: (3, i * 1.2) for i, k in enumerate(knowledge)})

# 그래프 그리기
plt.figure(figsize=(14, 10))

# 쿼리 노드 (사각형)
nx.draw_networkx_nodes(G, pos, nodelist=queries, node_color='lightblue', 
                      node_size=4000, node_shape='s')

# 지식 노드 (원형)
nx.draw_networkx_nodes(G, pos, nodelist=knowledge, node_color='lightgreen', 
                      node_size=3000, node_shape='o')

# 엣지
nx.draw_networkx_edges(G, pos, edge_color='gray', alpha=0.6, width=2)

# 레이블 - 더 자세한 설명으로
labels = {}
labels.update({q: label for q, label in zip(queries, query_labels)})
labels.update({k: label for k, label in zip(knowledge, knowledge_labels)})

nx.draw_networkx_labels(G, pos, labels, font_size=9, font_weight='bold')

plt.title('Ground Truth Mapping T: Q → P(K)\n(Bipartite Graph Visualization)', 
          fontsize=14, fontweight='bold', pad=20)

# 범례 추가
from matplotlib.patches import Patch
legend_elements = [
    Patch(facecolor='lightblue', label='Queries (Q)'),
    Patch(facecolor='lightgreen', label='Knowledge Elements (K)')
]
plt.legend(handles=legend_elements, loc='upper right')

plt.axis('off')
plt.tight_layout()
plt.show()

print("Graph created successfully!")
print(f"Number of nodes: {G.number_of_nodes()}")
print(f"Number of edges: {G.number_of_edges()}")
print("\nGround Truth Mappings:")
for q, k_list in ground_truth.items():
    print(f"  {q} → {k_list}")
