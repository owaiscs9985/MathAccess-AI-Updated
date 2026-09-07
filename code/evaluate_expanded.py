"""Expanded evaluation with 50 LaTeX expressions across 5 categories."""

import json
import time
from utils import setup_logger

logger = setup_logger("evaluate_expanded")

def run_expanded_evaluation():
    from decomposer import SemanticDecomposer
    from utils import count_nodes, ast_depth

    decomposer = SemanticDecomposer(use_llm=False)

    # 50 expressions across 5 categories (10 each)
    test_cases = [
        # Category 1: Simple algebraic (10)
        ("x + 1", "Simple binomial", ["Variable", "Operator", "Number"]),
        ("2x - 3", "Linear with coefficient", ["Operator", "Number"]),
        ("a + b + c", "Multiple addition", ["Operator", "Variable"]),
        ("5x + 2y - z", "Three-variable linear", ["Operator", "Variable", "Number"]),
        ("x", "Single variable", ["Variable"]),
        ("-3x", "Negative coefficient", ["Number", "Variable"]),
        ("a - b", "Simple subtraction", ["Operator", "Variable"]),
        ("2x + 3x", "Like terms", ["Operator", "Variable", "Number"]),
        ("-x + 4", "Negative variable", ["Operator", "Variable", "Number"]),
        ("0", "Zero constant", ["Number"]),

        # Category 2: Fractions (10)
        ("\\frac{a}{b}", "Simple fraction", ["Fraction", "Variable"]),
        ("\\frac{1}{2}", "Numeric fraction", ["Fraction", "Number"]),
        ("\\frac{x}{y}", "Variable fraction", ["Fraction", "Variable"]),
        ("\\frac{2x}{3}", "Coefficient fraction", ["Fraction", "Number"]),
        ("\\frac{a+b}{c}", "Binomial numerator", ["Fraction", "Operator", "Variable"]),
        ("\\frac{x}{y+z}", "Binomial denominator", ["Fraction", "Operator", "Variable"]),
        ("\\frac{a-b}{c+d}", "Binomial both sides", ["Fraction", "Operator", "Variable"]),
        ("\\frac{1}{x+1}", "Unit fraction", ["Fraction", "Operator", "Variable", "Number"]),
        ("\\frac{x^2}{y}", "Power in numerator", ["Fraction", "Superscript", "Variable"]),
        ("\\frac{a}{b} + \\frac{c}{d}", "Two fractions", ["Fraction", "Operator", "Variable"]),

        # Category 3: Powers and indices (10)
        ("x^2", "Simple square", ["Superscript", "Variable"]),
        ("x^3 + 1", "Cube with constant", ["Superscript", "Variable", "Number"]),
        ("a^2 + b^2", "Sum of squares", ["Superscript", "Operator", "Variable"]),
        ("x^2 + 2x + 1", "Quadratic", ["Superscript", "Operator", "Variable", "Number"]),
        ("x_i", "Simple subscript", ["Subscript", "Variable"]),
        ("x_1 + x_2", "Indexed variables", ["Subscript", "Operator", "Variable"]),
        ("a_{ij}", "Double subscript", ["Subscript", "Variable"]),
        ("x_{1}^{2}", "Combined super/sub", ["Subscript", "Superscript", "Variable"]),
        ("x^2 + y^2 + z^2", "Three squares", ["Superscript", "Operator", "Variable"]),
        ("2x^2 - 3x + 5", "Standard quadratic", ["Superscript", "Operator", "Variable", "Number"]),

        # Category 4: Complex nested (10)
        ("\\frac{x^2 + 1}{x - 3}", "Complex fraction", ["Fraction", "Superscript", "Operator"]),
        ("\\frac{x+1}{x-1} + \\frac{x-1}{x+1}", "Multiple fractions", ["Fraction", "Operator"]),
        ("(x + 1)(x - 2)", "Product of binomials", ["Group", "Operator", "Variable"]),
        ("\\frac{x^2 - 4}{x + 2}", "Difference of squares", ["Fraction", "Superscript", "Operator"]),
        ("(a + b)^2", "Binomial squared", ["Group", "Superscript", "Operator"]),
        ("\\frac{1}{x^2 + 1}", "Reciprocal quadratic", ["Fraction", "Superscript", "Operator", "Number"]),
        ("(x - 1)(x + 2)(x - 3)", "Three factors", ["Group", "Operator", "Variable"]),
        ("\\frac{a+b}{c} + \\frac{d}{e}", "Sum of fractions", ["Fraction", "Operator", "Variable"]),
        ("(x^2 + 1)^2", "Nested power", ["Group", "Superscript", "Operator", "Number"]),
        ("\\frac{(x+1)^2}{x-1}", "Power in fraction", ["Fraction", "Group", "Superscript", "Operator"]),

        # Category 5: Edge cases and operators (10)
        ("a + b - c + d", "Multiple ops", ["Operator", "Variable"]),
        ("x \\cdot y", "Multiplication dot", ["Variable"]),
        ("-a - b", "All negative", ["Operator", "Variable"]),
        ("\\frac{-x}{y}", "Negative numerator", ["Fraction", "Operator", "Variable"]),
        ("0 + x", "Zero addition", ["Operator", "Variable", "Number"]),
        ("1 \\cdot x", "Identity multiplication", ["Variable", "Number"]),
        ("x - x", "Self subtraction", ["Operator", "Variable"]),
        ("\\frac{0}{x}", "Zero numerator", ["Fraction", "Number", "Variable"]),
        ("a + (-b)", "Adding negative", ["Group", "Operator", "Variable"]),
        ("x + 0", "Add zero", ["Operator", "Variable", "Number"]),
    ]

    print("=" * 60)
    print("  EXPANDED EVALUATION: 50 Expressions")
    print("=" * 60)

    results = []
    total_nodes = 0
    total_depth = 0
    correct_types = 0
    total_types = 0
    category_results = {}

    for latex, desc, expected_types in test_cases:
        # Determine category
        # Category determined by position in the test list (10 per category)
        idx = len(results)
        if idx < 10:
            cat = "Category 1: Simple Algebraic"
        elif idx < 20:
            cat = "Category 2: Fractions"
        elif idx < 30:
            cat = "Category 3: Powers/Indices"
        elif idx < 40:
            cat = "Category 4: Complex/Nested"
        else:
            cat = "Category 5: Edge Cases"

        start = time.time()
        ast = decomposer.decompose(latex)
        elapsed = (time.time() - start) * 1000

        nodes = count_nodes(ast)
        depth = ast_depth(ast)
        total_nodes += nodes
        total_depth += depth

        # Check types
        all_nodes = _flatten_ast(ast)
        found_types = [n["type"] for n in all_nodes]
        types_found = sum(1 for t in expected_types if t in found_types)
        correct_types += types_found
        total_types += len(expected_types)

        results.append({
            "expression": desc,
            "latex": latex,
            "nodes": nodes,
            "depth": depth,
            "types_found": types_found,
            "types_expected": len(expected_types),
            "time_ms": elapsed
        })

        if cat not in category_results:
            category_results[cat] = {"total": 0, "correct": 0, "count": 0}
        category_results[cat]["total"] += len(expected_types)
        category_results[cat]["correct"] += types_found
        category_results[cat]["count"] += 1

    # Print results
    print("\n" + "-" * 60)
    print("  OVERALL RESULTS")
    print("-" * 60)
    accuracy = (correct_types / total_types) * 100
    avg_nodes = total_nodes / len(test_cases)
    avg_depth = total_depth / len(test_cases)
    print(f"  Total expressions:  {len(test_cases)}")
    print(f"  Overall accuracy:   {accuracy:.1f}%")
    print(f"  Avg nodes:          {avg_nodes:.1f}")
    print(f"  Avg depth:          {avg_depth:.1f}")
    print(f"  Total types tested: {total_types}")

    print("\n" + "-" * 60)
    print("  PER-CATEGORY RESULTS")
    print("-" * 60)
    for cat, data in category_results.items():
        cat_acc = (data["correct"] / data["total"]) * 100
        print(f"  {cat}: {cat_acc:.1f}% ({data['count']} expressions)")

    # Save results
    with open("output/expanded_evaluation.json", "w") as f:
        json.dump({
            "overall_accuracy": accuracy,
            "avg_nodes": avg_nodes,
            "avg_depth": avg_depth,
            "total_expressions": len(test_cases),
            "category_results": {k: {"accuracy": (v["correct"]/v["total"])*100, "count": v["count"]} 
                                for k, v in category_results.items()},
            "results": results
        }, f, indent=2)

    print(f"\n  Results saved to output/expanded_evaluation.json")
    return accuracy, avg_nodes, avg_depth, category_results


def _flatten_ast(ast):
    nodes = [ast]
    for child in ast.get("children", []):
        nodes.extend(_flatten_ast(child))
    return nodes


if __name__ == "__main__":
    run_expanded_evaluation()
