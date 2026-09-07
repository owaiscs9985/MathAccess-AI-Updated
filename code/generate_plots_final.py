import matplotlib.pyplot as plt
import numpy as np

categories = ["Simple\nAlgebraic", "Fractions", "Powers\n& Indices", "Complex\nNested", 
              "Edge\nCases", "Matrices", "Limits", "Integrals", "Piecewise", "Multivariable"]

# Rule-Based Data
rule_precision = [100, 100, 94.7, 70.0, 100, 100, 100, 100, 100, 87.5]
rule_recall = [72.7, 96.3, 62.1, 87.5, 83.3, 81.8, 68.9, 66.7, 68.1, 30.4]
rule_f1 = [84.2, 98.1, 75.0, 77.8, 90.9, 90.0, 81.6, 80.0, 81.0, 45.2]

# Mathstral (LLM) Data
llm_precision = [83.3, 77.1, 81.8, 63.2, 73.1, 75.0, 68.9, 54.8, 81.1, 71.7]
llm_recall = [90.9, 100, 62.1, 75.0, 79.2, 95.5, 68.9, 76.7, 91.5, 71.7]
llm_f1 = [87.0, 87.1, 70.6, 68.6, 76.0, 84.0, 68.9, 63.9, 86.0, 71.7]

x = np.arange(len(categories))
width = 0.25

# PLOT 1: Rule-Based P/R/F1
fig, ax = plt.subplots(figsize=(12, 5))
ax.bar(x - width, rule_precision, width, label='Precision', color='#2E86AB', edgecolor='black')
ax.bar(x, rule_recall, width, label='Recall', color='#A23B72', edgecolor='black')
ax.bar(x + width, rule_f1, width, label='F1-Score', color='#F18F01', edgecolor='black')
ax.set_ylabel('Score (%)', fontsize=12)
ax.set_title('Rule-Based Parser: Precision, Recall, F1 by Category (100 Expressions)', fontsize=13, fontweight='bold')
ax.set_xticks(x)
ax.set_xticklabels(categories, fontsize=9)
ax.legend(loc='upper right', fontsize=10)
ax.set_ylim(0, 110)
ax.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig('plot_precision_recall_f1_new.png', dpi=300, bbox_inches='tight')
plt.close()
print("Plot 1 saved: plot_precision_recall_f1_new.png")

# PLOT 2: Rule vs LLM F1
fig, ax = plt.subplots(figsize=(12, 5))
ax.bar(x - width/2, rule_f1, width, label='Rule-Based F1', color='#3498DB', edgecolor='black')
ax.bar(x + width/2, llm_f1, width, label='LLM (Mathstral) F1', color='#E67E22', edgecolor='black')
ax.set_ylabel('F1-Score (%)', fontsize=12)
ax.set_title('Rule-Based vs LLM Backend: F1-Score by Category', fontsize=13, fontweight='bold')
ax.set_xticks(x)
ax.set_xticklabels(categories, fontsize=9)
ax.legend(loc='upper right', fontsize=10)
ax.set_ylim(0, 110)
ax.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig('plot_llm_vs_rule_new.png', dpi=300, bbox_inches='tight')
plt.close()
print("Plot 2 saved: plot_llm_vs_rule_new.png")