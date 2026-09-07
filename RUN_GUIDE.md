# MathAccess-AI — How to Run Guide

## What You Need First
1. Python 3.10+ installed
2. Ollama installed (https://ollama.com)
3. Mathstral model: ollama pull mathstral:7b
4. Make sure Ollama is running: ollama serve

## Step 1: Install Dependencies
cd MathAccess-AI_Submission
pip install -r requirements.txt

## Step 2: Run the Main System
cd code
python main.py

Type an expression:
>>> x squared plus 1 over x minus 3

Ask questions:
>>> explain the exponent
>>> go to the denominator
>>> quit

## Step 3: Run Evaluations
From inside code folder:
python save_rule_results.py
python llm_full_metrics.py
python adaptation_test.py
python latency_test.py

## Step 4: Generate Figures
python generate_plots_final.py
python generate_latency_plot.py
python generate_perturbation_plot.py

## Troubleshooting
| Problem | Fix |
|---------|-----|
| ModuleNotFoundError | pip install -r requirements.txt |
| Ollama not responding | ollama serve |
| Mathstral not found | ollama pull mathstral:7b |
| No audio output | Check system volume |
