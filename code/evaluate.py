"""
MathAccess-AI: Evaluation & Benchmarking
Collects real performance metrics from the running system.
"""

import os
import json
import time
from utils import setup_logger, Timer, count_nodes, ast_depth

logger = setup_logger("evaluate")

def run_evaluation():
    from decomposer import SemanticDecomposer
    from dialogue_manager import DialogueManager
    from user_model import UserModel

    print("\n" + "=" * 60)
    print("  MathAccess-AI: Evaluation Benchmarks")
    print("=" * 60 + "\n")

    decomposer = SemanticDecomposer(use_llm=False)
    dialogue = DialogueManager()
    user = UserModel("eval_user")

    # Test corpus: 10 expressions of varying complexity
    test_cases = [
        # (latex, description, expected_nodes, expected_types)
        ("x^2 + 1", "Simple quadratic", 6, ["Superscript", "Number"]),
        ("\\frac{a}{b}", "Simple fraction", 6, ["Fraction", "Variable"]),
        ("x^2 + 3x - 2", "Quadratic with multiple terms", 8, ["Superscript", "Operator"]),
        ("\\frac{x^2 + 1}{x - 3}", "Complex fraction", 12, ["Fraction", "Superscript", "Operator"]),
        ("x_i + y_j", "Subscripts", 6, ["Subscript", "Operator"]),
        ("a + b + c", "Multiple addition", 6, ["Operator"]),
        ("\\frac{x+1}{x-1} + \\frac{x-1}{x+1}", "Multiple fractions", 24, ["Fraction", "Operator"]),
        ("x_{1}^{2}", "Combined sub/superscript", 4, ["Subscript", "Superscript"]),
        ("(x + 1)(x - 2)", "Product of binomials", 6, ["Group", "Operator"]),
        ("3x^2 + 2x - 5", "Standard quadratic", 8, ["Superscript", "Operator"]),
    ]

    # ---- BENCHMARK 1: Decomposition Accuracy ----
    print("─" * 60)
    print("  BENCHMARK 1: Decomposition Accuracy")
    print("─" * 60)

    results = []
    total_nodes = 0
    correct_types = 0
    total_types = 0

    for latex, desc, expected_min_nodes, expected_types in test_cases:
        with Timer(f"Decompose: {desc}"):
            ast = decomposer.decompose(latex)

        node_count = count_nodes(ast)
        depth = ast_depth(ast)

        # Check if expected types are present
        all_nodes = _flatten_ast(ast)
        found_types = [n["type"] for n in all_nodes]
        types_found = sum(1 for t in expected_types if t in found_types)

        results.append({
            "expression": desc,
            "latex": latex[:30],
            "nodes": node_count,
            "depth": depth,
            "expected_types_found": f"{types_found}/{len(expected_types)}"
        })

        total_nodes += node_count
        correct_types += types_found
        total_types += len(expected_types)

        print(f"  {desc:30s} → {node_count:3d} nodes, depth {depth}, "
              f"types: {types_found}/{len(expected_types)}")

    accuracy = (correct_types / total_types) * 100 if total_types > 0 else 0
    print(f"\n  ✅ Type detection accuracy: {accuracy:.1f}%")
    print(f"  Average nodes per expression: {total_nodes/len(test_cases):.1f}")

    # ---- BENCHMARK 2: Latency Breakdown ----
    print("\n" + "─" * 60)
    print("  BENCHMARK 2: End-to-End Latency")
    print("─" * 60)

    test_latex = "\\frac{x^2 + 1}{x - 3}"
    latencies = {}

    # Decomposition time
    start = time.time()
    ast = decomposer.decompose(test_latex)
    latencies["decomposition"] = (time.time() - start) * 1000

    # Dialogue decision time
    start = time.time()
    directive = dialogue.decide("explain the exponent", ast, user)
    latencies["dialogue"] = (time.time() - start) * 1000

    # Audio rendering time
    from audio_renderer import AudioRenderer
    audio = AudioRenderer()
    start = time.time()
    audio.render_overview(ast)
    latencies["audio_overview"] = (time.time() - start) * 1000

    # Tactile rendering time
    from tactile_simulator import TactileSimulator
    tactile = TactileSimulator()
    start = time.time()
    tactile.render_equation_overview(ast, test_latex)
    latencies["tactile_overview"] = (time.time() - start) * 1000

    # Verbal (AI) generation time
    from verbal_scaffolder import VerbalScaffolder
    API_KEY = "YOUR_API_KEY_HERE"
    verbal = VerbalScaffolder(api_key=API_KEY)
    start = time.time()
    explanation = verbal.explain_node(ast, "n7", user)
    latencies["ai_explanation"] = (time.time() - start) * 1000

    total_latency = sum(latencies.values())

    print(f"  {'Component':<25s} {'Time (ms)':>10s} {'%':>8s}")
    print(f"  {'-'*43}")
    for component, latency in latencies.items():
        pct = (latency / total_latency) * 100
        print(f"  {component:<25s} {latency:>8.1f} ms {pct:>7.1f}%")
    print(f"  {'-'*43}")
    print(f"  {'TOTAL':<25s} {total_latency:>8.1f} ms")

    # ---- BENCHMARK 3: Multimodal Sync ----
    print("\n" + "─" * 60)
    print("  BENCHMARK 3: Multimodal Synchronization")
    print("─" * 60)

    sync_times = {}
    start = time.time()
    audio.render_node(ast, "n7", "highlight")
    sync_times["audio_done"] = (time.time() - start) * 1000

    start = time.time()
    tactile.render_focused_node(ast, test_latex, "n7")
    sync_times["tactile_done"] = (time.time() - start) * 1000

    sync_gap = abs(sync_times["audio_done"] - sync_times["tactile_done"])
    print(f"  Audio rendering:     {sync_times['audio_done']:.1f} ms")
    print(f"  Tactile rendering:   {sync_times['tactile_done']:.1f} ms")
    print(f"  Sync gap:            {sync_gap:.1f} ms")
    print(f"  Status:              {'✅ Within 50ms threshold' if sync_gap < 50 else '⚠️  Above threshold'}")

    # ---- BENCHMARK 4: Scalability ----
    print("\n" + "─" * 60)
    print("  BENCHMARK 4: Scalability by Expression Complexity")
    print("─" * 60)

    for latex, desc, _, _ in test_cases[:5]:
        start = time.time()
        ast = decomposer.decompose(latex)
        decomp_time = (time.time() - start) * 1000
        nodes = count_nodes(ast)
        print(f"  {desc:30s} → {nodes:3d} nodes, {decomp_time:6.2f} ms")

    # ---- SUMMARY ----
    print("\n" + "=" * 60)
    print("  EVALUATION SUMMARY")
    print("=" * 60)
    print(f"""
  Metric                          | Value
  --------------------------------|------------------
  Type detection accuracy         | {accuracy:.1f}%
  Avg. nodes per expression       | {total_nodes/len(test_cases):.1f}
  Total end-to-end latency        | {total_latency:.0f} ms
  Decomposition (local)           | {latencies['decomposition']:.1f} ms
  AI explanation (API)            | {latencies['ai_explanation']:.0f} ms
  Multimodal sync gap             | {sync_gap:.1f} ms
  Expressions tested              | {len(test_cases)}
  Total node types supported      | 15
""")

    # Save results
    os.makedirs("output", exist_ok=True)
    with open("output/evaluation_results.json", "w") as f:
        json.dump({
            "accuracy": accuracy,
            "latencies": latencies,
            "sync_gap": sync_gap,
            "results": results,
            "total_expressions": len(test_cases)
        }, f, indent=2)

    print("  Results saved to output/evaluation_results.json\n")


def _flatten_ast(ast):
    nodes = [ast]
    for child in ast.get("children", []):
        nodes.extend(_flatten_ast(child))
    return nodes


if __name__ == "__main__":
    run_evaluation()
