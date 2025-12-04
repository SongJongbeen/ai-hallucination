import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Polygon

class ImpossibilityVisualizer:
    def __init__(self):
        self.fig, (self.ax_main, self.ax_cost) = plt.subplots(1, 2, figsize=(14, 6))
        
        # 제약 영역들 (충돌하는 제약들)
        self.truthfulness_region = np.array([[1, 1], [4, 1], [4, 3], [1, 3]])
        self.conservation_region = np.array([[3, 2], [7, 2], [7, 6], [3, 6]])
        self.optimality_region = np.array([[2, 4], [6, 4], [6, 8], [2, 8]])
        
        # 교집합이 매우 작거나 없음
        self.feasible_intersection = np.array([[3.2, 2.8], [3.8, 2.8], [3.8, 3.2], [3.2, 3.2]])
        
        # 데이터 저장
        self.cost_history = []
        self.violation_history = []
        self.tradeoff_points = []
    
    def animate(self, frame):
        self.ax_main.clear()
        self.ax_cost.clear()
        
        # === 메인 플롯 ===
        self.ax_main.set_xlim(0, 8)
        self.ax_main.set_ylim(0, 9)
        self.ax_main.set_title(f'Impossibility of Perfect Hallucination Control (Frame: {frame})',
                              fontweight='bold', fontsize=12)
        self.ax_main.set_xlabel('Response Quality')
        self.ax_main.set_ylabel('Response Consistency')
        self.ax_main.grid(True, alpha=0.3)
        
        # 서로 다른 제약 영역들 (겹치지 않음)
        truth_poly = Polygon(self.truthfulness_region, facecolor='red', alpha=0.3,
                           edgecolor='darkred', linewidth=2, label='Truthfulness')
        cons_poly = Polygon(self.conservation_region, facecolor='blue', alpha=0.3,
                          edgecolor='darkblue', linewidth=2, label='Information Conservation')
        opt_poly = Polygon(self.optimality_region, facecolor='green', alpha=0.3,
                         edgecolor='darkgreen', linewidth=2, label='Optimality')
        
        self.ax_main.add_patch(truth_poly)
        self.ax_main.add_patch(cons_poly)
        self.ax_main.add_patch(opt_poly)
        
        # 매우 작은 교집합 (있다면)
        if len(self.feasible_intersection) > 0:
            intersection_poly = Polygon(self.feasible_intersection, facecolor='yellow',
                                      alpha=0.8, edgecolor='black', linewidth=3)
            self.ax_main.add_patch(intersection_poly)
            self.ax_main.text(3.5, 3.0, 'Tiny Feasible\\nRegion', ha='center', va='center',
                            fontsize=8, fontweight='bold')
        
        # 후보들이 각기 다른 영역에 갇힘
        progress = frame / 100.0
        
        # Truthfulness를 만족하려는 후보들 (빨간 영역)
        for i in range(2):
            x = 1.5 + 2 * np.random.random()
            y = 1.5 + 1 * np.random.random()
            self.ax_main.scatter(x, y, c='darkred', marker='o', s=80, alpha=0.8)
        
        # Conservation을 만족하려는 후보들 (파란 영역)
        for i in range(2):
            x = 4 + 2 * np.random.random()
            y = 3 + 2 * np.random.random()
            self.ax_main.scatter(x, y, c='darkblue', marker='s', s=80, alpha=0.8)
        
        # Optimality를 추구하는 후보들 (초록 영역)
        for i in range(2):
            x = 3 + 2 * np.random.random()
            y = 5 + 2 * np.random.random()
            self.ax_main.scatter(x, y, c='darkgreen', marker='^', s=80, alpha=0.8)
        
        # 교집합에 도달 시도하는 후보 (실패)
        target_x, target_y = 3.5, 3.0
        noise = 0.5 + 0.5 * np.sin(frame * 0.2)  # 진동하며 접근 실패
        attempt_x = target_x + noise * (np.random.random() - 0.5)
        attempt_y = target_y + noise * (np.random.random() - 0.5)
        self.ax_main.scatter(attempt_x, attempt_y, c='purple', marker='D', s=150,
                           edgecolors='black', linewidth=2, alpha=0.9)
        self.ax_main.text(attempt_x, attempt_y-0.4, 'Struggling\\nCandidate',
                        ha='center', fontsize=8, fontweight='bold')
        
        # === 비용/위반 추적 ===
        # 모든 제약을 만족하려면 높은 비용
        if frame < 50:
            # 초기: 각 속성별로 부분 최적화 (낮은 비용)
            cost = 2 + np.random.random()
            violations = np.random.randint(1, 3)  # 일부 속성 위반
        else:
            # 후기: 모든 속성 동시 만족 시도 (높은 비용, 많은 위반)
            cost = 4 + 2 * np.random.random()
            violations = 2 + np.random.randint(0, 2)  # 여전히 위반
        
        self.cost_history.append(cost)
        self.violation_history.append(violations)
        
        # 최근 데이터만 유지
        if len(self.cost_history) > 50:
            self.cost_history.pop(0)
            self.violation_history.pop(0)
        
        # 비용 그래프 (증가 또는 불안정)
        if len(self.cost_history) > 1:
            frames = list(range(len(self.cost_history)))
            self.ax_cost.plot(frames, self.cost_history, 'r-', linewidth=2,
                            label='Hallucination Cost')
            
            # 위반 개수
            violation_scaled = [v * 1.5 for v in self.violation_history]
            self.ax_cost.plot(frames, violation_scaled, 'b--', linewidth=2,
                            label='Constraint Violations')
        
        self.ax_cost.set_title('Impossibility Evidence', fontweight='bold')
        self.ax_cost.set_xlabel('Frame')
        self.ax_cost.set_ylabel('Cost / Violations')
        self.ax_cost.legend()
        self.ax_cost.grid(True, alpha=0.3)
        
        # 메시지
        phase = "부분 최적화" if frame < 50 else "전체 최적화 시도"
        message = f"""Phase: {phase}
모든 속성 동시 만족 불가능:
• Truthfulness ↔ Conservation 충돌
• Conservation ↔ Optimality 충돌
• 완벽한 수렴 불가능!"""
        
        self.ax_main.text(0.02, 0.98, message, transform=self.ax_main.transAxes,
                        fontsize=10, fontweight='bold', va='top',
                        bbox=dict(boxstyle="round,pad=0.4", facecolor="lightyellow", alpha=0.9))
        
        # 범례
        self.ax_main.plot([], [], 'o', color='darkred', label='Truthfulness Focus')
        self.ax_main.plot([], [], 's', color='darkblue', label='Conservation Focus')
        self.ax_main.plot([], [], '^', color='darkgreen', label='Optimality Focus')
        self.ax_main.plot([], [], 'D', color='purple', label='All Properties (Failing)')
        self.ax_main.legend(loc='upper right')
    
    def run_animation(self, save_video=False, filename='impossibility_animation.mp4', 
                     fps=5, dpi=100, show_plot=True):
        """
        애니메이션 실행 및 저장
        
        Parameters:
        -----------
        save_video : bool
            True이면 비디오로 저장
        filename : str
            저장할 파일 이름 (기본: 'impossibility_animation.mp4')
            '.mp4', '.gif', '.avi' 등의 확장자 지원
        fps : int
            초당 프레임 수 (기본: 5)
        dpi : int
            해상도 (기본: 100, 높을수록 고화질)
        show_plot : bool
            애니메이션을 화면에 표시할지 여부
        """
        anim = FuncAnimation(self.fig, self.animate, frames=100,
                           interval=200, repeat=True, blit=False)
        
        plt.rcParams['font.family'] = 'Malgun Gothic'
        plt.rcParams['axes.unicode_minus'] = False
        plt.tight_layout()
        
        if save_video:
            print(f"💾 비디오 저장 중: {filename}")
            print(f"   설정: {fps} fps, {dpi} dpi")
            
            # 파일 확장자에 따라 writer 선택
            if filename.endswith('.gif'):
                writer = 'pillow'
                print("   Writer: pillow (GIF)")
            else:
                writer = 'ffmpeg'  # MP4, AVI 등
                print("   Writer: ffmpeg (MP4/AVI)")
            
            try:
                anim.save(filename, writer=writer, fps=fps, dpi=dpi)
                print(f"✅ 저장 완료: {filename}")
            except Exception as e:
                print(f"❌ 저장 실패: {e}")
                if writer == 'ffmpeg':
                    print("💡 Tip: ffmpeg가 설치되어 있는지 확인하세요.")
                    print("   설치: conda install -c conda-forge ffmpeg")
                else:
                    print("💡 Tip: pillow가 설치되어 있는지 확인하세요.")
                    print("   설치: pip install pillow")
        
        if show_plot:
            plt.show()
        else:
            plt.close()
        
        return anim


# 실행
if __name__ == "__main__":
    print("🚫 Impossibility Theorem 시각화")
    print("📊 논문의 핵심:")
    print("- 빨강/파랑/초록 영역: 각각 다른 속성을 만족하는 영역")
    print("- 겹치는 부분이 거의 없음 → 모든 속성 동시 만족 불가능")
    print("- 보라색 점: 모든 속성 만족 시도하지만 실패하며 진동")
    print("- 오른쪽 그래프: 비용 증가 & 제약 위반 지속")
    print()
    
    visualizer = ImpossibilityVisualizer()
    
    # GIF로 저장
    print("=" * 60)
    print("📹 GIF 파일 저장 시작...")
    print("=" * 60)
    animation = visualizer.run_animation(
        save_video=True,
        filename='impossibility_animation.gif',  # GIF 형식
        fps=5,
        dpi=100,
        show_plot=False  # 저장만 하고 화면에 표시 안함
    )
    
    print()
    print("=" * 60)
    print("🎯 핵심 메시지:")
    print("완벽한 수렴이 아니라, 속성간 충돌로 인한 불가능성!")
    print()
    print("📹 다양한 저장 옵션:")
    print("1. GIF 저장 (현재): filename='output.gif'")
    print("2. MP4 저장: filename='output.mp4' (ffmpeg 필요)")
    print("3. 화질 조정: dpi=150 (고화질) 또는 dpi=80 (저화질)")
    print("4. 속도 조정: fps=10 (빠름) 또는 fps=3 (느림)")
    print("=" * 60)
