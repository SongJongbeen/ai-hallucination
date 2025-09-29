# 계층적 트리 구조 시각화 - 완전한 코드
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import matplotlib.lines as mlines
import numpy as np

# 샘플 데이터 생성
queries = ['q1: What is AI?', 'q2: How does ML work?', 'q3: What is deep learning?']
knowledge = ['k1: AI definition', 'k2: ML algorithms', 'k3: Neural networks', 
            'k4: Deep architectures', 'k5: Training methods']

# Ground Truth Mapping T(q)
ground_truth = {
    'q1': ['k1', 'k2'],
    'q2': ['k2', 'k3', 'k5'], 
    'q3': ['k3', 'k4', 'k5']
}

# 짧은 키에서 인덱스로의 매핑 생성
knowledge_key_to_index = {f'k{i+1}': i for i in range(len(knowledge))}

fig, ax = plt.subplots(1, 1, figsize=(16, 12))

# 루트 노드 (Ground Truth Mapping T)
root_box = FancyBboxPatch((7, 9), 3, 1, boxstyle="round,pad=0.1", 
                         facecolor='lightblue', edgecolor='black', linewidth=2)
ax.add_patch(root_box)
ax.text(8.5, 9.5, 'T: Q → P(K)', ha='center', va='center', fontweight='bold', fontsize=14)
ax.text(8.5, 9.2, 'Ground Truth Mapping', ha='center', va='center', fontsize=10)

# 쿼리 노드들
query_positions = [(3, 6.5), (8.5, 6.5), (14, 6.5)]
query_colors = ['lightcoral', 'lightblue', 'lightgreen']

for i, (q, pos) in enumerate(zip(['q1', 'q2', 'q3'], query_positions)):
    # 쿼리 박스
    query_box = FancyBboxPatch((pos[0]-1.2, pos[1]-0.4), 2.4, 0.8, boxstyle="round,pad=0.05",
                              facecolor=query_colors[i], edgecolor='blue', linewidth=1.5)
    ax.add_patch(query_box)
    
    # 쿼리 레이블
    query_desc = queries[i].split(': ')[1]
    ax.text(pos[0], pos[1]+0.1, q, ha='center', va='center', fontweight='bold', fontsize=12)
    ax.text(pos[0], pos[1]-0.2, query_desc, ha='center', va='center', fontsize=9)
    
    # 루트에서 쿼리로의 연결선
    ax.plot([8.5, pos[0]], [9, pos[1]+0.4], 'k-', alpha=0.7, linewidth=2)
    
    # 해당 쿼리의 지식 요소들
    k_list = ground_truth[q]
    num_k = len(k_list)
    
    # 지식 요소들의 위치 계산
    if num_k == 1:
        k_positions = [(pos[0], 4)]
    elif num_k == 2:
        k_positions = [(pos[0] - 1, 4), (pos[0] + 1, 4)]
    else:  # num_k == 3
        k_positions = [(pos[0] - 1.5, 4), (pos[0], 4), (pos[0] + 1.5, 4)]
    
    for j, (k, k_pos) in enumerate(zip(k_list, k_positions)):
        # 지식 요소 박스
        k_box = FancyBboxPatch((k_pos[0]-0.6, k_pos[1]-0.3), 1.2, 0.6, boxstyle="round,pad=0.05",
                              facecolor='lightgreen', edgecolor='green', linewidth=1)
        ax.add_patch(k_box)
        
        # 지식 요소 레이블
        k_desc = knowledge[knowledge_key_to_index[k]].split(': ')[1]
        ax.text(k_pos[0], k_pos[1]+0.1, k, ha='center', va='center', fontweight='bold', fontsize=10)
        ax.text(k_pos[0], k_pos[1]-0.15, k_desc, ha='center', va='center', fontsize=8)
        
        # 쿼리에서 지식으로의 연결선
        ax.plot([pos[0], k_pos[0]], [pos[1]-0.4, k_pos[1]+0.3], 'g-', alpha=0.7, linewidth=1.5)

# 공유되는 지식 요소 분석
shared_knowledge = {}
for k_id in ['k1', 'k2', 'k3', 'k4', 'k5']:
    queries_with_k = []
    for q_id, k_list in ground_truth.items():
        if k_id in k_list:
            queries_with_k.append(q_id)
    if len(queries_with_k) > 1:
        shared_knowledge[k_id] = queries_with_k

# 범례 및 설명 추가
legend_y = 2.5
ax.text(1, legend_y, 'Shared Knowledge Elements:', fontweight='bold', fontsize=12)
legend_y -= 0.3

for k_id, q_list in shared_knowledge.items():
    k_desc = knowledge[knowledge_key_to_index[k_id]].split(': ')[1]
    ax.text(1, legend_y, f'• {k_id} ({k_desc}): shared by {", ".join(q_list)}', fontsize=10)
    legend_y -= 0.2

ax.set_xlim(-1, 17)
ax.set_ylim(1, 11)
ax.set_title('Hierarchical Representation of Ground Truth Mapping\nDefinition 9: T: Q → P(K)', 
             fontsize=16, fontweight='bold', pad=25)

ax.axis('off')
plt.tight_layout()
plt.show()
