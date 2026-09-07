import json
import sys
sys.path.insert(0, ".")

from decomposer import SemanticDecomposer

def flatten_ast(ast):
    nodes = [ast]
    for child in ast.get("children", []):
        nodes.extend(flatten_ast(child))
    return nodes

with open("corpus.json", "r") as f:
    corpus = json.load(f)

d = SemanticDecomposer(use_llm=False)
cats = ["matrices", "limits", "integrals", "piecewise", "multivariable"]

for c in cats:
    cat_data = corpus["categories"][c]
    tp = 0
    fn = 0
    for expr in cat_data["expressions"]:
        latex = expr["latex"]
        expected = expr["expected_types"]
        try:
            ast = d.decompose(latex)
            found = [n["type"] for n in flatten_ast(ast)]
            for et in expected:
                if et in found:
                    tp += 1
                else:
                    fn += 1
        except:
            fn += len(expected)
    recall = tp / (tp + fn) * 100 if (tp + fn) > 0 else 0
    print(f"{c:20s} | Rule-Based Recall: {recall:.1f}%")