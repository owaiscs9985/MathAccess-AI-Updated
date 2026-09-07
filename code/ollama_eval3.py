import json
import requests
import re
import time

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "mathstral:7b"

def ask_ollama(latex):
    prompt = f"""Look at this LaTeX: {latex}

Which of these types are present? Fraction, Numerator, Denominator, Superscript, Subscript, Base, Exponent, Integral, Limit, Derivative, Matrix, Cases, Function, Variable, Number, Operator, Group, Expression.

Answer with ONLY a comma-separated list on ONE line. Example: Fraction, Variable, Number"""

    try:
        response = requests.post(OLLAMA_URL, json={"model": MODEL_NAME, "prompt": prompt, "stream": False}, timeout=120)
        result = response.json()["response"].strip()
        return result
    except Exception as e:
        return f"ERROR: {str(e)[:50]}"

def extract_types_from_reply(reply):
    """Extract type names from various response formats."""
    known_types = ["Fraction", "Numerator", "Denominator", "Superscript", "Subscript", 
                   "Base", "Exponent", "Integral", "Limit", "Derivative", "Matrix", 
                   "Cases", "Function", "Variable", "Number", "Operator", "Group", "Expression"]
    
    # Clean the reply: remove numbering, periods, newlines
    cleaned = re.sub(r'\d+\.\s*', '', reply)  # Remove "1.", "2." etc
    cleaned = cleaned.replace('.', ' ').replace('\n', ' ')
    
    # Find all known type words in the cleaned reply
    found = []
    for t in known_types:
        if t in cleaned:
            found.append(t)
    
    return found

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
        
        found_types = extract_types_from_reply(ollama_reply)
        
        for et in expected_types:
            if et in found_types:
                cat_tp += 1
            else:
                cat_fn += 1
        
        print(f"[{i:2d}/{len(cat_data['expressions'])}] {latex[:35]:35s} -> Found: {found_types}")
        time.sleep(0.5)
    
    recall = cat_tp / (cat_tp + cat_fn) * 100 if (cat_tp + cat_fn) > 0 else 0
    results[cat_name] = {"recall": round(recall, 1), "tp": cat_tp, "fn": cat_fn}
    print(f"{cat_name}: Recall={recall:.1f}%")

with open("llm_mathstral_results_v3.json", "w") as f:
    json.dump(results, f, indent=2)

print("\n=== SUMMARY ===")
for cat, data in results.items():
    print(f"{cat:20s} | Recall: {data['recall']:5.1f}%")
print("Saved to llm_mathstral_results_v3.json")