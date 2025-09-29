import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

def score(p):  # concave log-score
    return np.log(p)

x = np.linspace(0.01, 0.99, 200)
fig, ax = plt.subplots(figsize=(6, 4))

# 두 에이전트의 belief 경로: 서로 교차
beliefs1 = np.linspace(0.2, 0.8, 30)
beliefs2 = np.linspace(0.8, 0.2, 30)

def animate(frame):
    ax.clear()
    p1, p2 = beliefs1[frame], beliefs2[frame]
    agg = (p1 + p2) / 2.0

    s1, s2, s_agg = score(p1), score(p2), score(agg)
    # (단순) 기여: 각 점수 - 집계점수의 균등분배
    p1_contrib = s1 - s_agg / 2
    p2_contrib = s2 - s_agg / 2
    total = p1_contrib + p2_contrib  # 보존 여부 확인

    ax.plot(x, score(x), label="Concave Score log(p)")
    ax.scatter([p1, p2, agg], [s1, s2, s_agg], s=100,
               c=["blue", "blue", "red"])
    ax.plot([p1, p2], [s1, s2], "--", label="Mean of individual scores")

    ax.set_ylim(-4, 0)
    ax.legend()
    ax.set_title(f"Jensen Gap → Σ p_i = {total:.3f} (≠ 0) | frame {frame+1}")

ani = animation.FuncAnimation(fig, animate, frames=len(beliefs1),
                              interval=600, repeat=True)
plt.show()
