import matplotlib.pyplot as plt
import numpy as np

loads = [0.1, 0.3, 0.5, 0.6, 0.7, 0.9]
strategies = [0, 0, 0, 0, 1, 1]  # 0 = audio_plus_verbal, 1 = full_multimodal

fig, ax = plt.subplots(figsize=(8, 4))
ax.step(loads, strategies, where='post', linewidth=3, color='#2E86AB')
ax.set_xlabel('Cognitive Load', fontsize=12)
ax.set_ylabel('Strategy', fontsize=12)
ax.set_yticks([0, 1])
ax.set_yticklabels(['audio_plus_verbal', 'full_multimodal'], fontsize=11)
ax.set_title('Adaptation Threshold: Cognitive Load vs Strategy', fontsize=14, fontweight='bold')
ax.axvline(x=0.6, color='red', linestyle='--', alpha=0.5, label='Design Threshold (L > 0.6)')
ax.legend(fontsize=9)
ax.grid(axis='x', alpha=0.3)

plt.tight_layout()
plt.savefig('plot_perturbation_new.png', dpi=300, bbox_inches='tight')
plt.close()
print("Perturbation plot saved: plot_perturbation_new.png")