import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt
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
print("Knowledge key mapping:", knowledge_key_to_index)

# 관련성 매트릭스 생성
relevance_matrix = np.zeros((len(queries), len(knowledge)))
query_names = [f'Q{i+1}' for i in range(len(queries))]
knowledge_names = [f'K{i+1}' for i in range(len(knowledge))]

# Ground truth에 따라 매트릭스 채우기
for i, q in enumerate(['q1', 'q2', 'q3']):
    for k in ground_truth[q]:
        j = knowledge_key_to_index[k]  # 매핑을 사용해서 인덱스 찾기
        relevance_matrix[i, j] = 1

print("Relevance matrix:")
print(relevance_matrix)

# 히트맵 생성
plt.figure(figsize=(12, 8))
df = pd.DataFrame(relevance_matrix, 
                 index=query_names, 
                 columns=knowledge_names)

# 색상 팔레트 개선 및 셀 크기 조정
sns.heatmap(df, annot=True, cmap='RdYlBu_r', cbar_kws={'label': 'Relevance'}, 
           linewidths=0.5, square=True, fmt='g', annot_kws={'size': 14, 'weight': 'bold'})

plt.title('Ground Truth Mapping Matrix T(q)', fontsize=16, fontweight='bold', pad=20)
plt.xlabel('Knowledge Elements (K)', fontsize=12)
plt.ylabel('Queries (Q)', fontsize=12)

# 실제 지식 요소 설명을 x축 레이블로 추가
ax = plt.gca()
ax.set_xticklabels([k.split(': ')[1] for k in knowledge], rotation=45, ha='right')
ax.set_yticklabels([q.split(': ')[1] for q in queries], rotation=0)

plt.tight_layout()
plt.show()

print("\nGround Truth Mappings:")
for i, (q, k_list) in enumerate(ground_truth.items()):
    query_desc = queries[i].split(': ')[1]
    knowledge_desc = [knowledge[knowledge_key_to_index[k]].split(': ')[1] for k in k_list]
    print(f"  {query_desc} → {knowledge_desc}")
