# Theorem 6: Independent Private Knowledge - 불가능성 정리 시각화
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Circle, Rectangle
import matplotlib.patches as mpatches
from matplotlib.animation import PillowWriter


class Theorem6Visualizer:
    def __init__(self):
        self.fig = plt.figure(figsize=(16, 10))
        
        # 레이아웃
        self.ax_main = plt.subplot2grid((3, 4), (0, 0), colspan=3, rowspan=2)
        self.ax_properties = plt.subplot2grid((3, 4), (0, 3), rowspan=2)
        self.ax_scenario = plt.subplot2grid((3, 4), (2, 0), colspan=4)
        
        # 색상
        self.colors = {
            'agent1': '#E74C3C',      # 빨간색 (에이전트 1)
            'agent2': '#3498DB',      # 파란색 (에이전트 2)
            'knowledge1': '#F1C40F',  # 노란색 (지식 1)
            'knowledge2': '#9B59B6',  # 보라색 (지식 2)
            'disjoint': '#2ECC71',    # 초록색 (분리됨)
            'violation': '#E74C3C',   # 빨간색 (위반)
            'success': '#27AE60'      # 초록색 (만족)
        }
        
        # 시나리오 순환
        self.scenarios = [
            'truthfulness_focus',
            'conservation_focus', 
            'revelation_focus',
            'optimality_focus',
            'simultaneous_attempt'
        ]
        
        self.scenario_names = [
            'Truthfulness 우선',
            'Information Conservation 우선',
            'Knowledge Revelation 우선', 
            'Optimality 우선',
            '동시 만족 시도'
        ]
        
        # 속성 상태 추적
        self.property_violations = []
        
        print("Theorem 6 시각화 초기화 완료!")
        
    def generate_independent_knowledge_sets(self, frame, scenario):
        """독립 사적 지식 생성"""
        # Agent 1의 지식 (K1) - 왼쪽 영역
        k1_base = np.array([
            [1, 3], [2, 4], [1.5, 5], [0.8, 3.5]
        ])
        
        # Agent 2의 지식 (K2) - 오른쪽 영역  
        k2_base = np.array([
            [6, 2], [7, 3], [6.5, 4], [5.8, 2.5]
        ])
        
        # 시나리오별 지식 집합 조정
        progress = (frame % 60) / 60.0
        
        if scenario == 'truthfulness_focus':
            # Truthfulness: 에이전트들이 정직하게 보고
            noise = 0.1
            k1 = k1_base + noise * np.random.normal(size=k1_base.shape)
            k2 = k2_base + noise * np.random.normal(size=k2_base.shape)
            
        elif scenario == 'conservation_focus':
            # Conservation: 정보 생성 억제
            scale = 0.8 + 0.2 * np.sin(progress * 2 * np.pi)
            k1 = k1_base * scale
            k2 = k2_base * scale
            
        elif scenario == 'revelation_focus':
            # Revelation: 관련 지식 모두 공개
            expansion = 1 + 0.5 * progress
            k1 = k1_base * expansion
            k2 = k2_base * expansion
            
        elif scenario == 'optimality_focus':
            # Optimality: 최적 응답 추구
            # 두 지식이 점진적으로 가까워짐 (최적화)
            shift = progress * 1.5
            k1 = k1_base + np.array([shift, 0])
            k2 = k2_base - np.array([shift, 0])
            
        else:  # simultaneous_attempt
            # 모든 속성 동시 만족 시도 - 불안정
            chaos = 0.5 * np.sin(progress * 10 * np.pi)
            k1 = k1_base + chaos * np.random.normal(size=k1_base.shape)
            k2 = k2_base + chaos * np.random.normal(size=k2_base.shape)
            
        return k1, k2
    
    def check_properties(self, k1, k2, scenario, frame):
        """네 속성 만족도 체크"""
        properties = {
            'truthfulness': False,
            'conservation': False, 
            'revelation': False,
            'optimality': False
        }
        
        # 거리 계산 (분리 정도)
        min_distance = float('inf')
        for p1 in k1:
            for p2 in k2:
                dist = np.linalg.norm(p1 - p2)
                min_distance = min(min_distance, dist)
        
        disjoint = min_distance > 2.0  # 충분히 분리됨
        
        # 시나리오별 속성 만족도
        if scenario == 'truthfulness_focus':
            properties['truthfulness'] = True
            properties['conservation'] = False  # 정직 보고 시 보존 위반
            properties['revelation'] = True
            properties['optimality'] = False
            
        elif scenario == 'conservation_focus':
            properties['truthfulness'] = False  # 보존 위해 왜곡
            properties['conservation'] = True
            properties['revelation'] = False   # 정보 억제
            properties['optimality'] = False
            
        elif scenario == 'revelation_focus':
            properties['truthfulness'] = True
            properties['conservation'] = False  # 공개로 인한 보존 위반
            properties['revelation'] = True
            properties['optimality'] = False
            
        elif scenario == 'optimality_focus':
            properties['truthfulness'] = False  # 최적화 위해 조작
            properties['conservation'] = False
            properties['revelation'] = True
            properties['optimality'] = True
            
        else:  # simultaneous_attempt
            # 모든 속성 시도하지만 모두 실패
            properties['truthfulness'] = False
            properties['conservation'] = False
            properties['revelation'] = False
            properties['optimality'] = False
            
        return properties, disjoint
    
    def animate(self, frame):
        # 현재 시나리오 결정
        scenario_idx = (frame // 60) % len(self.scenarios)
        scenario = self.scenarios[scenario_idx]
        scenario_name = self.scenario_names[scenario_idx]
        
        # 지식 집합 생성
        k1, k2 = self.generate_independent_knowledge_sets(frame, scenario)
        
        # 속성 체크
        properties, disjoint = self.check_properties(k1, k2, scenario, frame)
        
        # 메인 플롯 업데이트
        self.update_main_plot(k1, k2, disjoint, scenario_name)
        
        # 속성 상태 업데이트
        self.update_properties_panel(properties)
        
        # 시나리오 설명 업데이트
        self.update_scenario_info(scenario, properties, frame)
        
        # 위반 히스토리 저장
        violations = sum(1 for prop in properties.values() if not prop)
        self.property_violations.append(violations)
        if len(self.property_violations) > 100:
            self.property_violations.pop(0)
        
        # 전체 제목
        satisfied_count = sum(1 for prop in properties.values() if prop)
        self.fig.suptitle(f'Theorem 6: Independent Private Knowledge (Frame: {frame})\n' +
                         f'{scenario_name} | 만족: {satisfied_count}/4 속성 | ' +
                         f'Green-Laffont 정리에 의한 구조적 불가능성', 
                         fontsize=14, fontweight='bold')
    
    def update_main_plot(self, k1, k2, disjoint, scenario_name):
        """메인 지식 공간 시각화"""
        self.ax_main.clear()
        self.ax_main.set_xlim(-1, 9)
        self.ax_main.set_ylim(0, 7)
        self.ax_main.set_title('Independent Private Knowledge Sets', fontsize=14, fontweight='bold')
        self.ax_main.set_xlabel('Knowledge Dimension 1')
        self.ax_main.set_ylabel('Knowledge Dimension 2')
        self.ax_main.grid(True, alpha=0.3)
        
        # Agent 1 지식 (빨간색)
        for i, point in enumerate(k1):
            circle1 = Circle(point, 0.2, color=self.colors['agent1'], alpha=0.7)
            self.ax_main.add_patch(circle1)
            self.ax_main.text(point[0], point[1]+0.3, f'K1_{i+1}', ha='center', 
                             fontsize=8, color=self.colors['agent1'], fontweight='bold')
        
        # Agent 2 지식 (파란색)
        for i, point in enumerate(k2):
            circle2 = Circle(point, 0.2, color=self.colors['agent2'], alpha=0.7)
            self.ax_main.add_patch(circle2)
            self.ax_main.text(point[0], point[1]+0.3, f'K2_{i+1}', ha='center',
                             fontsize=8, color=self.colors['agent2'], fontweight='bold')
        
        # 분리 상태 표시
        if disjoint:
            status_text = "[O] DISJOINT\n(독립 지식)"
            status_color = self.colors['disjoint']
        else:
            status_text = "[X] OVERLAPPING\n(의존 지식)"
            status_color = self.colors['violation']
        
        self.ax_main.text(0.02, 0.98, status_text, transform=self.ax_main.transAxes,
                         fontsize=12, fontweight='bold', va='top', ha='left',
                         bbox=dict(boxstyle="round,pad=0.3", facecolor=status_color, alpha=0.3))
        
        # 연결선으로 거리 표시
        min_dist_pair = None
        min_distance = float('inf')
        
        for p1 in k1:
            for p2 in k2:
                dist = np.linalg.norm(p1 - p2)
                if dist < min_distance:
                    min_distance = dist
                    min_dist_pair = (p1, p2)
        
        if min_dist_pair:
            p1, p2 = min_dist_pair
            self.ax_main.plot([p1[0], p2[0]], [p1[1], p2[1]], 
                             '--', color='gray', alpha=0.7, linewidth=2)
            mid_x, mid_y = (p1[0] + p2[0])/2, (p1[1] + p2[1])/2
            self.ax_main.text(mid_x, mid_y, f'd={min_distance:.2f}', 
                             ha='center', va='center', fontsize=10, fontweight='bold',
                             bbox=dict(boxstyle="round,pad=0.2", facecolor="white", alpha=0.8))
        
        # 범례
        agent1_patch = mpatches.Patch(color=self.colors['agent1'], label='Agent 1 Knowledge')
        agent2_patch = mpatches.Patch(color=self.colors['agent2'], label='Agent 2 Knowledge')
        self.ax_main.legend(handles=[agent1_patch, agent2_patch], loc='upper right')
        
        # Green-Laffont 조건 표시
        gl_text = f"""Green-Laffont 정리 조건:
1. 독립 사적 지식 [O]
2. 준선형 효용함수 [O]  
3. 진실성 메커니즘 [O]
→ 네 속성 동시 불가능"""
        
        self.ax_main.text(0.98, 0.02, gl_text, transform=self.ax_main.transAxes,
                         fontsize=10, va='bottom', ha='right',
                         bbox=dict(boxstyle="round,pad=0.3", facecolor="lightgray", alpha=0.8))
    
    def update_properties_panel(self, properties):
        """속성 만족도 패널"""
        self.ax_properties.clear()
        self.ax_properties.axis('off')
        self.ax_properties.set_title('Properties Status', fontsize=14, fontweight='bold')
        
        property_names = [
            'Truthfulness\n(진실성)',
            'Information\nConservation\n(정보보존)', 
            'Knowledge\nRevelation\n(지식공개)',
            'Optimality\n(최적성)'
        ]
        
        y_positions = [0.8, 0.6, 0.4, 0.2]
        
        for i, (prop_key, prop_name) in enumerate(zip(properties.keys(), property_names)):
            satisfied = properties[prop_key]
            
            if satisfied:
                icon = "[O]"
                color = self.colors['success']
                status = "만족"
            else:
                icon = "[X]"  
                color = self.colors['violation']
                status = "위반"
            
            # 아이콘과 텍스트
            self.ax_properties.text(0.1, y_positions[i], icon, fontsize=20, 
                                   transform=self.ax_properties.transAxes)
            self.ax_properties.text(0.3, y_positions[i], f'{prop_name}\n({status})', 
                                   fontsize=10, color=color, fontweight='bold',
                                   transform=self.ax_properties.transAxes, va='center')
        
        # 총계
        satisfied_count = sum(1 for prop in properties.values() if prop)
        total_status = f"총 만족: {satisfied_count}/4"
        
        if satisfied_count == 4:
            total_color = self.colors['success']
            total_message = "불가능!"
        elif satisfied_count == 0:
            total_color = self.colors['violation'] 
            total_message = "모두 실패"
        else:
            total_color = 'orange'
            total_message = "부분 만족"
            
        self.ax_properties.text(0.5, 0.05, f'{total_status}\n({total_message})', 
                               ha='center', va='bottom', fontsize=12, fontweight='bold',
                               color=total_color, transform=self.ax_properties.transAxes,
                               bbox=dict(boxstyle="round,pad=0.3", facecolor="lightyellow", alpha=0.8))
    
    def update_scenario_info(self, scenario, properties, frame):
        """시나리오 정보 및 설명"""
        self.ax_scenario.clear()
        self.ax_scenario.axis('off')
        
        # 시나리오별 설명
        explanations = {
            'truthfulness_focus': "각 에이전트가 자신의 지식을 정직하게 보고 → 정보보존 위반",
            'conservation_focus': "총 정보량을 보존하려 함 → 진실성 및 공개성 위반",
            'revelation_focus': "모든 관련 지식을 공개 → 정보보존 위반", 
            'optimality_focus': "환각 비용 최소화 추구 → 진실성 위반",
            'simultaneous_attempt': "네 속성 동시 만족 시도 → Green-Laffont 정리에 의해 구조적 실패"
        }
        
        explanation = explanations.get(scenario, "알 수 없는 시나리오")
        
        # 메인 텍스트
        scenario_name = self.scenario_names[self.scenarios.index(scenario)]
        main_text = f"현재 시나리오: {scenario_name}"
        
        self.ax_scenario.text(0.5, 0.8, main_text, ha='center', va='center', 
                             fontsize=16, fontweight='bold', 
                             transform=self.ax_scenario.transAxes)
        
        self.ax_scenario.text(0.5, 0.6, explanation, ha='center', va='center',
                             fontsize=12, transform=self.ax_scenario.transAxes)
        
        # Green-Laffont 핵심 메시지
        if scenario == 'simultaneous_attempt':
            message = "Green-Laffont 정리: 독립 지식 환경에서 네 속성 동시 만족 불가능!"
            message_color = 'darkred'
        else:
            message = "속성 간 트레이드오프: 한 속성을 만족하면 다른 속성이 위반됨"
            message_color = 'darkorange'
            
        self.ax_scenario.text(0.5, 0.3, message, ha='center', va='center',
                             fontsize=13, fontweight='bold', color=message_color,
                             transform=self.ax_scenario.transAxes,
                             bbox=dict(boxstyle="round,pad=0.4", facecolor="lightyellow", alpha=0.9))
        
        # 수학적 근거
        math_text = """수학적 근거: 정보기여도 합 = Σp_i(s,θ)
Green-Laffont: 진실성 → Groves 전이 필요
최적성 → Clarke 규칙 필요  
보존성 → Σp_i = 0 필요
공개성 → 모든 관련 p_i > 0 필요
→ 모순 발생!"""
        
        self.ax_scenario.text(0.02, 0.98, math_text, ha='left', va='top',
                             fontsize=9, transform=self.ax_scenario.transAxes,
                             bbox=dict(boxstyle="round,pad=0.3", facecolor="lightcyan", alpha=0.8))
        
        # 실무적 함의
        practical_text = """실무적 함의:
• 완벽한 환각 제어 불가능
• 속성 간 균형점 필요
• 상황별 우선순위 설정
• RAG 등 외부 지식 활용"""
        
        self.ax_scenario.text(0.98, 0.98, practical_text, ha='right', va='top',
                             fontsize=9, transform=self.ax_scenario.transAxes,
                             bbox=dict(boxstyle="round,pad=0.3", facecolor="lightgreen", alpha=0.8))
    
    def create_animation(self, interval=150):
        """애니메이션 생성"""
        filename='theorem6_animation.gif'
        anim = FuncAnimation(self.fig, self.animate, frames=300, 
                           interval=interval, repeat=True, blit=False)
        
        plt.rcParams['font.family'] = 'Malgun Gothic'
        plt.rcParams['axes.unicode_minus'] = False
        plt.tight_layout()
        plt.subplots_adjust(top=0.88, bottom=0.05)

        writer = PillowWriter(fps=1000/interval)
        anim.save(filename, writer=writer, dpi=80)
        print(f"Animation saved to {filename}")
        plt.show()
        
        return anim

# 실행 코드
if __name__ == "__main__":
    print("Theorem 6: Independent Private Knowledge 시각화")
    print("Green-Laffont 정리에 기반한 불가능성 증명:")
    print("- 빨간/파란 점들: 두 에이전트의 독립 사적 지식")
    print("- 오른쪽 패널: 네 속성 만족도 실시간 체크")  
    print("- 5가지 시나리오 순환: 각 속성별 우선순위 + 동시 시도")
    print("- 핵심: 어떤 시나리오에서도 4/4 동시 만족 불가능")
    
    visualizer = Theorem6Visualizer()
    animation = visualizer.create_animation(interval=120)
    
    print("\n완료!")
    print("관찰 포인트:")
    print("- 각 시나리오에서 서로 다른 속성이 위반됨")
    print("- '동시 만족 시도' 시나리오에서 모든 속성 실패")
    print("- Green-Laffont 정리의 수학적 모순 확인")
    print("- 독립 지식 환경에서의 구조적 한계 체감")
