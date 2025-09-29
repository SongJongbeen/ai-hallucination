# demo_multi_agents.py
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

def score(p):
    return np.log(p)

frames = 40
agents_beliefs = [
    np.linspace(0.2, 0.8, frames),  # Agent 1
    np.linspace(0.7, 0.3, frames),  # Agent 2
    np.linspace(0.4, 0.9, frames)   # Agent 3
]

x = np.linspace(0.01, 0.99, 200)
fig, ax = plt.subplots(figsize=(6, 4))

def animate(frame):
    ax.clear()
    beliefs = [b[frame] for b in agents_beliefs]
    agg = np.mean(beliefs)

    scores = [score(p) for p in beliefs]
    s_agg = score(agg)

    contribs = [s - s_agg/len(beliefs) for s in scores]
    total = sum(contribs)

    ax.plot(x, score(x), label="Concave Score log(p)")
    ax.scatter(beliefs, scores, s=80, label="Agents")
    ax.scatter([agg], [s_agg], s=100, label="Aggregate")
    # 보조선 (최소-최대 연결)
    bmin, bmax = min(beliefs), max(beliefs)
    smin, smax = scores[beliefs.index(bmin)], scores[beliefs.index(bmax)]
    ax.plot([bmin, bmax], [smin, smax], "--", label="Span")

    ax.set_ylim(-4, 0)
    ax.legend()
    ax.set_title(f"Multi-agent Jensen Gap → Σ p_i = {total:.3f} (≠ 0) | frame {frame+1}")

ani = animation.FuncAnimation(fig, animate, frames=frames,
                              interval=500, repeat=True)
plt.show()
