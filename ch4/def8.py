import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Circle, FancyBboxPatch

class StatementSpaceVisualization:
    def __init__(self):
        self.fig, self.ax = plt.subplots(1, 1, figsize=(16, 12))
        self.ax.set_xlim(-2, 14)
        self.ax.set_ylim(-2, 12)
        self.ax.set_aspect('equal')
        self.ax.axis('off')
        
        # Color scheme
        self.colors = {
            'L': '#E8F4FD',  # Light blue for L
            'Q': '#FFE6CC',  # Light orange for Q
            'R': '#E6F3E6',  # Light green for R
            'K': '#F0E6FF'   # Light purple for K
        }
        
        # Initialize reusable objects to avoid recreation
        self.setup_base_elements()
        self.setup_reusable_objects()
        
    def setup_base_elements(self):
        """Set up static elements of the visualization"""
        # Statement Space L (main circle)
        self.L_circle = Circle((6, 6), 5, facecolor=self.colors['L'],
                               edgecolor='black', linewidth=3, alpha=0.4)
        self.ax.add_patch(self.L_circle)
        
        # Query Space Q (subset of L)
        self.Q_circle = Circle((4, 7.5), 2.2, facecolor=self.colors['Q'],
                               edgecolor='blue', linewidth=2.5, alpha=0.7)
        self.ax.add_patch(self.Q_circle)
        
        # Response Space R (subset of L)
        self.R_circle = Circle((8, 4.5), 2.2, facecolor=self.colors['R'],
                               edgecolor='green', linewidth=2.5, alpha=0.7)
        self.ax.add_patch(self.R_circle)
        
        # Knowledge Space K (separate rectangle)
        self.K_rect = FancyBboxPatch((11.5, 3), 2, 8,
                                     boxstyle="round,pad=0.15",
                                     facecolor=self.colors['K'],
                                     edgecolor='purple',
                                     linewidth=2.5, alpha=0.7)
        self.ax.add_patch(self.K_rect)
        
        # Static Labels
        self.ax.text(6, -1, 'Statement Space L (Metric Space)',
                     fontsize=18, ha='center', weight='bold')
        self.ax.text(4, 10.2, 'Query Space Q\n(Interrogative)',
                     fontsize=14, ha='center', weight='bold', color='blue')
        self.ax.text(8, 2, 'Response Space R\n(Declarative)',
                     fontsize=14, ha='center', weight='bold', color='green')
        self.ax.text(12.5, 2.5, 'Knowledge\nSpace K',
                     fontsize=14, ha='center', weight='bold', color='purple')
        
        # Mathematical notation
        self.ax.text(1, 11, r'$L$: Metric space with distance $d_S$',
                     fontsize=14, style='italic',
                     bbox=dict(boxstyle="round,pad=0.3", facecolor='white', alpha=0.8))
        self.ax.text(1, 10.2, r'$Q \subset L$, $R \subset L$',
                     fontsize=14, style='italic',
                     bbox=dict(boxstyle="round,pad=0.3", facecolor='white', alpha=0.8))
        self.ax.text(1, 9.4, r'$K: L \rightarrow P(K)$',
                     fontsize=14, style='italic',
                     bbox=dict(boxstyle="round,pad=0.3", facecolor='white', alpha=0.8))
    
    def setup_reusable_objects(self):
        """Create reusable objects for animation efficiency"""
        # Query points - create once, hide initially
        self.q1_scatter = self.ax.scatter(3.5, 8, c='blue', s=120, marker='^',
                                          alpha=0, zorder=6, edgecolors='darkblue', linewidth=2)
        self.q2_scatter = self.ax.scatter(4.5, 7, c='blue', s=120, marker='^',
                                          alpha=0, zorder=6, edgecolors='darkblue', linewidth=2)
        self.q3_scatter = self.ax.scatter(3.8, 6.5, c='blue', s=120, marker='^',
                                          alpha=0, zorder=6, edgecolors='darkblue', linewidth=2)
        
        # Response points - create once, hide initially
        self.r1_scatter = self.ax.scatter(7.5, 5, c='green', s=120, marker='o',
                                          alpha=0, zorder=6, edgecolors='darkgreen', linewidth=2)
        self.r2_scatter = self.ax.scatter(8.5, 4, c='green', s=120, marker='o',
                                          alpha=0, zorder=6, edgecolors='darkgreen', linewidth=2)
        self.r3_scatter = self.ax.scatter(7.8, 3.5, c='green', s=120, marker='o',
                                          alpha=0, zorder=6, edgecolors='darkgreen', linewidth=2)
        
        # Knowledge nodes as circles - create once, hide initially
        self.k_nodes = []
        k_positions = [(12.5, 9.5), (12.5, 8), (12.5, 6.5), (12.5, 5), (12.5, 3.5)]
        for i, (x, y) in enumerate(k_positions):
            circle = Circle((x, y), 0.2, facecolor='purple',
                            edgecolor='darkmagenta', linewidth=2, alpha=0)
            self.ax.add_patch(circle)
            self.k_nodes.append(circle)
        
        # Connection lines - create once, hide initially
        self.connection_lines = []
        # Pre-create all possible connection lines
        connection_data = [
            # q1 connections (red)
            ((3.5, 8), (12.5, 9.5), 'red', 3),
            ((3.5, 8), (12.5, 8), 'red', 3),
            ((3.5, 8), (12.5, 6.5), 'red', 3),
            # q2 connections (orange)
            ((4.5, 7), (12.5, 8), 'orange', 2.5),
            ((4.5, 7), (12.5, 5), 'orange', 2.5),
            # q3 connection (gold)
            ((3.8, 6.5), (12.5, 3.5), 'gold', 2),
            # r1 connection (darkgreen)
            ((7.5, 5), (12.5, 9.5), 'darkgreen', 2),
            # r2 connection (darkgreen)
            ((8.5, 4), (12.5, 6.5), 'darkgreen', 2),
        ]
        
        for start, end, color, width in connection_data:
            line = plt.Line2D([start[0], end[0]], [start[1], end[1]],
                              color=color, linewidth=width, alpha=0, zorder=4)
            self.ax.add_line(line)
            self.connection_lines.append(line)
        
        # Distance line (reusable)
        self.distance_line = plt.Line2D([3.5, 4.5], [8, 7],
                                        color='orange', linewidth=4, linestyle='--',
                                        alpha=0, zorder=5)
        self.ax.add_line(self.distance_line)
        
        # Text objects - create once, update content
        self.q_labels = [
            self.ax.text(3.2, 8.3, '', fontsize=12, weight='bold', color='blue', alpha=0),
            self.ax.text(4.2, 7.3, '', fontsize=12, weight='bold', color='blue', alpha=0),
            self.ax.text(3.5, 6.8, '', fontsize=12, weight='bold', color='blue', alpha=0)
        ]
        
        self.r_labels = [
            self.ax.text(7.8, 5.2, '', fontsize=12, weight='bold', color='green', alpha=0),
            self.ax.text(8.8, 4.2, '', fontsize=12, weight='bold', color='green', alpha=0),
            self.ax.text(8.1, 3.7, '', fontsize=12, weight='bold', color='green', alpha=0)
        ]
        
        self.k_labels = [
            self.ax.text(12.9, 9.5, '', fontsize=12, weight='bold', color='purple', va='center', alpha=0),
            self.ax.text(12.9, 8, '', fontsize=12, weight='bold', color='purple', va='center', alpha=0),
            self.ax.text(12.9, 6.5, '', fontsize=12, weight='bold', color='purple', va='center', alpha=0),
            self.ax.text(12.9, 5, '', fontsize=12, weight='bold', color='purple', va='center', alpha=0),
            self.ax.text(12.9, 3.5, '', fontsize=12, weight='bold', color='purple', va='center', alpha=0)
        ]
        
        # Progress text
        self.progress_text = self.ax.text(13, 0.5, '', fontsize=10,
                                          bbox=dict(boxstyle="round,pad=0.2", facecolor='lightgray', alpha=0.7))
        
        # Annotation text
        self.annotation_text = self.ax.text(2, 8.5, '', fontsize=11, weight='bold',
                                            bbox=dict(boxstyle="round,pad=0.4", facecolor='yellow', alpha=0),
                                            ha='left')
        
        # Distance annotation
        self.distance_text = self.ax.text(4, 7.7, '', fontsize=14, color='orange',
                                          weight='bold', ha='center', alpha=0,
                                          bbox=dict(boxstyle="round,pad=0.2", facecolor='white', alpha=0))
    
    def animate(self, frame):
        """Optimized animation function using object reuse"""
        # Update progress
        self.progress_text.set_text(f'Frame: {frame}/200')
        
        # Query points animation
        if frame > 30:
            self.q1_scatter.set_alpha(0.9)
            self.q2_scatter.set_alpha(0.9)
            self.q3_scatter.set_alpha(0.9)
            self.q_labels[0].set_text('q₁')
            self.q_labels[1].set_text('q₂')
            self.q_labels[2].set_text('q₃')
            for label in self.q_labels:
                label.set_alpha(1.0)
        
        # Response points animation
        if frame > 50:
            self.r1_scatter.set_alpha(0.9)
            self.r2_scatter.set_alpha(0.9)
            self.r3_scatter.set_alpha(0.9)
            self.r_labels[0].set_text('r₁')
            self.r_labels[1].set_text('r₂')
            self.r_labels[2].set_text('r₃')
            for label in self.r_labels:
                label.set_alpha(1.0)
        
        # Knowledge nodes animation
        if frame > 70:
            k_names = ['k₁', 'k₂', 'k₃', 'k₄', 'k₅']
            for i in range(5):
                if frame > 70 + i * 10:
                    self.k_nodes[i].set_alpha(0.9)
                    self.k_labels[i].set_text(k_names[i])
                    self.k_labels[i].set_alpha(1.0)
        
        # Connection mappings animation
        if frame > 120:
            alpha = min((frame - 120) / 40, 1.0)
            for line in self.connection_lines:
                line.set_alpha(alpha)
        
        # Annotations animation
        if frame > 140:
            self.annotation_text.set_text('Non-trivial query q₁:\nIntegrates multiple\nknowledge subsets')
            self.annotation_text.get_bbox_patch().set_alpha(0.8)
            self.annotation_text.set_alpha(1.0)
            
            self.distance_line.set_alpha(0.8)
            self.distance_text.set_text(r'$d_S(q_1, q_2)$')
            self.distance_text.set_alpha(1.0)
            self.distance_text.get_bbox_patch().set_alpha(0.9)
        
        # Return empty list since we're not using blit=True
        return []
    
    def create_animation(self):
        """Create and return the animation"""
        anim = FuncAnimation(self.fig, self.animate, frames=200,
                             interval=150, repeat=True, blit=False)
        plt.suptitle('Definition 8: Statement Space - Dynamic Visualization\n' +
                     'Metric Space with Query/Response Subspaces and Knowledge Mapping',
                     fontsize=20, weight='bold', y=0.95)
        return anim

# Usage
if __name__ == "__main__":
    viz = StatementSpaceVisualization()
    animation = viz.create_animation()
    
    # 선택: GIF로 저장하려면 아래 주석 해제
    # animation.save('def8_optimized.gif', writer='pillow', fps=10)
    
    plt.tight_layout()
    plt.show()
