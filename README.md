# MathAccess-AI

## Adaptive Multimodal Framework for Accessible Mathematical Learning

### Overview
MathAccess-AI transforms LaTeX mathematical expressions into adaptive, interactive, and multimodal learning experiences for blind and visually impaired (BVI) learners.

### System Requirements
- Python 3.10+
- macOS or Windows
- 8 GB RAM
- Ollama installed (https://ollama.com)

### Installation
1. Install dependencies: pip install -r requirements.txt
2. Install Ollama: https://ollama.com
3. Pull model: ollama pull mathstral:7b

### Running the System
cd code
python main.py

### Running Evaluations
cd code
python save_rule_results.py
python llm_full_metrics.py
python adaptation_test.py
python latency_test.py

### Folder Structure
- code/ — Source code
- corpus/ — 100-expression corpus
- results/ — Evaluation results
- figures/ — Plots
- audio/ — Audio samples
- tactile/ — Tactile images
- paper/ — LaTeX and PDF

### Key Results
- Rule-based: 100% precision on 7/10 categories
- LLM (Mathstral-7B): improves recall on 6/10 categories
- Latency: 3304 ms
- Adaptation: 5 profiles + perturbation
