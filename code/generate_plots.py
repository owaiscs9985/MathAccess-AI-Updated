import json
import matplotlib.pyplot as plt
import numpy as np

# Load rule-based results
with open("rule_based_full_metrics.json", "r") as f:
    rule_data = json.load(f)

# Load Mathstral results
with open("llm_mathstral_full_metrics_final.json", "r") as f:
    llm_data = json.load(f)

categories = ["simple_algebraic", "fractions", "powers_indices", "complex_nested", 
              "edge_cases", "matrices", "limits", "integrals", "piecewise", "multivariable"]

display_names = ["Simple\nAlgebraic", "Fractions", "Powers\n& Indices", "Complex\nNested", 
                 "Edge\nCases", "Matrices", "Limits", "Integrals", "Piecewise", "Multivariable"]

rule_precision = [rule_data[c]["precision"] for c in categories]
rule_recall = [rule_data[c]["recall"] for c in categories]
rule_f1 = [rule_data[c]["f1"] for c in categories]

llm_precision = [llm_data[c]["precision"] for c in categories]
llm_recall = [llm_data[c]["recall"] for c in categories]
llm_f1 = [llm_data[c]["f1"] for c in categories]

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
ax.set_xticklabels(display_names, fontsize=9)
ax.legend(loc='upper right', fontsize=10)
ax.set_ylim(0, 110)
ax.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig('plot_precision_recall_f1_new.png', dpi=300, bbox_inches='tight')
plt.close()
print("✅ Plot 1 saved: plot_precision_recall_f1_new.png")

# PLOT 2: Rule vs LLM F1 comparison
fig, ax = plt.subplots(figsize=(12, 5))
ax.bar(x - width/2, rule_f1, width, label='Rule-Based F1', color='#3498DB', edgecolor='black')
ax.bar(x + width/2, llm_f1, width, label='LLM (Mathstral) F1', color='#E67E22', edgecolor='black')
ax.set_ylabel('F1-Score (%)', fontsize=12)
ax.set_title('Rule-Based vs LLM Backend: F1-Score by Category', fontsize=13, fontweight='bold')
ax.set_xticks(x)
ax.set_xticklabels(display_names, fontsize=9)
ax.legend(loc='upper right', fontsize=10)
ax.set_ylim(0, 110)
ax.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig('plot_llm_vs_rule_new.png', dpi=300, bbox_inches='tight')
plt.close()
print("✅ Plot 2 saved: plot_llm_vs_rule_new.png")