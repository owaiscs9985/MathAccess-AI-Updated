import json
import requests
import time

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "mathstral:7b"

def ask_ollama(latex):
    prompt = f"""Look at this LaTeX: {latex}

Which of these types are present? Fraction, Numerator, Denominator, Superscript, Subscript, Base, Exponent, Integral, Limit, Derivative, Matrix, Cases, Function, Variable, Number, Operator, Group, Expression.

Answer with only those words."""

    try:
        response = requests.post(OLLAMA_URL, json={"model": MODEL_NAME, "prompt": prompt, "stream": False}, timeout=120)
        result = response.json()["response"].strip()
        return result
    except Exception as e:
        return f"ERROR: {str(e)[:50]}"

with open("corpus.json", "r") as f:
    corpus = json.load(f)

categories = ["matrices", "limits", "integrals", "piecewise", "multivariable"]
results = {}

for cat_name in categories:
    cat_data = corpus["categories"][cat_name]
    cat_tp = 0
    cat_fn = 0
    print(f"\n=== {cat_name} ===")
    for i, expr in enumerate(cat_data["expressions"], 1):
        latex = expr["latex"]
        expected_types = expr["expected_types"]
        ollama_reply = ask_ollama(latex)
        
        # Parse Ollama's comma-separated list
        found_types = [t.strip() for t in ollama_reply.split(",")]
        
        for et in expected_types:
            if et in found_types:
                cat_tp += 1
            else:
                cat_fn += 1
        
        print(f"[{i:2d}/{len(cat_data['expressions'])}] {latex[:35]:35s} -> {ollama_reply[:60]}")
        time.sleep(0.5)
    
    recall = cat_tp / (cat_tp + cat_fn) * 100 if (cat_tp + cat_fn) > 0 else 0
    results[cat_name] = {"recall": round(recall, 1), "tp": cat_tp, "fn": cat_fn}
    print(f"{cat_name}: Recall={recall:.1f}%")

with open("llm_mathstral_results.json", "w") as f:
    json.dump(results, f, indent=2)

print("\n=== SUMMARY ===")
for cat, data in results.items():
    print(f"{cat:20s} | Recall: {data['recall']:5.1f}%")
print("Saved to llm_mathstral_results.json")