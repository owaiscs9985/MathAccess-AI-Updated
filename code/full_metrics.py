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

print("=" * 70)
print("  RULE-BASED PARSER — ALL 10 CATEGORIES (Precision, Recall, F1)")
print("=" * 70)

for cat_name, cat_data in corpus["categories"].items():
    tp = 0
    fn = 0
    fp = 0
    
    for expr in cat_data["expressions"]:
        latex = expr["latex"]
        expected = expr["expected_types"]
        try:
            ast = d.decompose(latex)
            found = [n["type"] for n in flatten_ast(ast)]
            
            # True positives: expected types that were found
            for et in expected:
                if et in found:
                    tp += 1
                else:
                    fn += 1
            
            # False positives: found types that were NOT expected
            # (excluding structural types like Equation, Expression, Numerator, Denominator, Base, Exponent)
            exclude = {"Equation", "Expression", "Numerator", "Denominator", "Base", "Exponent", "Group"}
            for ft in found:
                if ft not in expected and ft not in exclude:
                    fp += 1
        except:
            fn += len(expected)
    
    precision = tp / (tp + fp) * 100 if (tp + fp) > 0 else 100
    recall = tp / (tp + fn) * 100 if (tp + fn) > 0 else 0
    f1 = 2 * precision * recall / (precision + recall) if (precision + recall) > 0 else 0
    
    print(f"{cat_name:25s} | P: {precision:5.1f}% | R: {recall:5.1f}% | F1: {f1:5.1f}% | TP:{tp} FP:{fp} FN:{fn}")