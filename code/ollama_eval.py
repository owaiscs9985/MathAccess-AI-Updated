import json
import re
import requests
import time

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:3b"

def parse_with_ollama(latex):
    prompt = f"""Parse this LaTeX into a JSON Abstract Semantic Tree.
Return ONLY valid JSON, no explanation.
LaTeX: {latex}
Use node types: Fraction, Numerator, Denominator, Superscript, Subscript, Base, Exponent, Integral, Limit, Derivative, Matrix, Cases, Function, Variable, Number, Operator, Group, Expression.
JSON:"""
    try:
        response = requests.post(OLLAMA_URL, json={"model": MODEL_NAME, "prompt": prompt, "stream": False}, timeout=60)
        result = response.json()["response"]
        json_match = re.search(r'\{.*\}', result, re.DOTALL)
        return json.loads(json_match.group()) if json_match else None
    except Exception as e:
        print(f"[Ollama error: {str(e)[:50]}]")
        return None

def extract_types_from_json(obj, types_found=None):
    if types_found is None:
        types_found = []
    if isinstance(obj, dict):
        for key, value in obj.items():
            types_found.append(key)
            extract_types_from_json(value, types_found)
    elif isinstance(obj, list):
        for item in obj:
            extract_types_from_json(item, types_found)
    return types_found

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
        llm_json = parse_with_ollama(latex)
        if llm_json:
            found_types = extract_types_from_json(llm_json)
            for et in expected_types:
                if et in found_types:
                    cat_tp += 1
                else:
                    cat_fn += 1
            status = "OK"
        else:
            cat_fn += len(expected_types)
            found_types = []
            status = "FAIL"
        print(f"[{i:2d}/{len(cat_data['expressions'])}] {latex[:35]:35s} -> {status}")
        time.sleep(0.5)
    recall = cat_tp / (cat_tp + cat_fn) * 100 if (cat_tp + cat_fn) > 0 else 0
    results[cat_name] = {"recall": round(recall, 1), "tp": cat_tp, "fn": cat_fn}
    print(f"{cat_name}: Recall={recall:.1f}%")

with open("llm_ollama_results.json", "w") as f:
    json.dump(results, f, indent=2)

print("\n=== SUMMARY ===")
for cat, data in results.items():
    print(f"{cat:20s} | Recall: {data['recall']:5.1f}%")
print("Saved to llm_ollama_results.json")