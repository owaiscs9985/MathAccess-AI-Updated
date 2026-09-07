import json
import time
import sys
sys.path.insert(0, ".")
from decomposer import SemanticDecomposer

with open("corpus.json", "r") as f:
    corpus = json.load(f)

d = SemanticDecomposer(use_llm=False)

all_times = []
for cat_name, cat_data in corpus["categories"].items():
    for expr in cat_data["expressions"]:
        latex = expr["latex"]
        start = time.time()
        ast = d.decompose(latex)
        elapsed = (time.time() - start) * 1000
        all_times.append(elapsed)

avg_time = sum(all_times) / len(all_times)
min_time = min(all_times)
max_time = max(all_times)

print(f"\nLatency across {len(all_times)} expressions:")
print(f"  Average: {avg_time:.2f} ms")
print(f"  Min: {min_time:.2f} ms")
print(f"  Max: {max_time:.2f} ms")