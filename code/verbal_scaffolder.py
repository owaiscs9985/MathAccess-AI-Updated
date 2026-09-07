"""
MathAccess-AI: Verbal Scaffolder (AI-Powered via Ollama)
Uses local Mathstral-7B model via Ollama for natural language explanations.
"""

import os
import requests
from utils import setup_logger, find_node_by_id, Timer

logger = setup_logger("verbal_scaffolder")


class VerbalScaffolder:
    """Generates AI explanations using Ollama's local API."""

    def __init__(self, output_dir: str = "output"):
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
        self.model_name = "mathstral:7b"
        self.ollama_url = "http://localhost:11434/api/generate"
        logger.info(f"Verbal Scaffolder initialized (Ollama: {self.model_name})")

    def explain_node(self, ast, target_node_id, user_model, intent="EXPLAIN_NODE"):
        node = find_node_by_id(ast, target_node_id)
        if node is None:
            return "I couldn't find that part of the equation."

        prefs = user_model.get_modality_preferences()
        verbosity = prefs.get("verbosity", "detailed")

        equation_latex = ast.get("_source", "")
        node_type = node.get("type", "unknown")
        node_value = node.get("value", "")

        prompt = f"""You are a math tutor for a blind student. Explain one specific part.

Equation: {equation_latex}
Part: {node_type} (value: {node_value})

Use non-visual language. Address the student as "you". Be specific to this equation.
Verbosity: {verbosity}"""

        return self._generate(prompt)

    def explain_step(self, ast, user_model, current_step="start"):
        equation = ast.get("_source", "")
        prompt = f"""You are a math tutor for a blind student.
Problem: {equation}
Give the NEXT step. Do NOT solve fully. Use non-visual language."""

        return self._generate(prompt, max_tokens=100)

    def _generate(self, prompt, max_tokens=250):
        try:
            response = requests.post(
                self.ollama_url,
                json={"model": self.model_name, "prompt": prompt, "stream": False, "options": {"temperature": 0.7}},
                timeout=120
            )
            return response.json()["response"].strip()
        except Exception as e:
            logger.warning(f"Ollama failed: {e}")
            return "Let me help you understand this step by step."