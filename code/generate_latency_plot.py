import matplotlib.pyplot as plt

stages = ['Semantic Decomp.\n(0.63 ms)', 'Dialogue Decision\n(<1 ms)', 'Audio Rendering\n(20 ms)', 'Tactile Rendering\n(220 ms)', 'AI Explanation\n(3052 ms)']
times = [0.63, 1, 20, 220, 3052]
colors = ['#1ABC9C', '#1ABC9C', '#1ABC9C', '#1ABC9C', '#F39C12']

fig, ax = plt.subplots(figsize=(10, 5))
bars = ax.barh(stages, times, color=colors, edgecolor='black')
ax.set_xlabel('Time (ms)', fontsize=12)
ax.set_title('End-to-End Latency Breakdown (Total: 3304 ms)', fontsize=14, fontweight='bold')
ax.set_xscale('log')

for bar, val in zip(bars, times):
    if val > 100:
        ax.text(bar.get_width()/2., bar.get_y() + bar.get_height()/2., f'{val:.0f} ms', ha='center', va='center', fontsize=10, fontweight='bold', color='white')
    else:
        ax.text(bar.get_width() + 2, bar.get_y() + bar.get_height()/2., f'{val:.2f} ms', ha='left', va='center', fontsize=9)

plt.tight_layout()
plt.savefig('plot_latency_breakdown_new.png', dpi=300, bbox_inches='tight')
plt.close()
print("Latency plot saved: plot_latency_breakdown_new.png")