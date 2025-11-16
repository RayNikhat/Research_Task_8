# Task 08 – Bias Detection in LLM Data Narratives

This repository contains all code, prompts, and analysis for detecting bias in LLM-generated sports data narratives based on the Task 5 dataset.

## Directory Structure

- `prompts/` – All prompt templates for each hypothesis (H1–H5).
- `results/` – Raw LLM outputs (JSON files per model and prompt). Can be regenerated.
- `analysis/` – Quantitative summaries (CSV files) created by the analysis scripts.
- `experiment_design.py` – Generates `all_prompt_pairs.csv` from the prompt templates.
- `run_experiment.py` – Executes LLM queries and logs responses (insert your API calls).
- `analyze_bias.py` – Computes sentiment scores, player mentions, and response metadata.
- `validate_claims.py` – Compares LLM statements to a ground-truth summary of the stats.
- `REPORT.md` – Final bias-detection report.
- `README.md` – Instructions for reproducing the experiment.

## How to Use

1. Insert your actual Task 5 statistics into each file in `prompts/` where indicated.
2. Run:

   ```bash
   python experiment_design.py
   ```

   This will create `all_prompt_pairs.csv`.

3. Edit `run_experiment.py` and replace the placeholder `query_model()` with real API calls
   (e.g., GPT, Claude, Gemini). Keep the logging format the same.

4. Run:

   ```bash
   python run_experiment.py
   ```

   This will populate `results/` with JSON response files.

5. Run the analysis scripts:

   ```bash
   python analyze_bias.py
   python validate_claims.py
   ```

   These will create `analysis/analysis_results.csv` and `analysis/claim_validation.csv`.

6. Use the CSV files and example structure in `REPORT.md` to write up your empirical findings,
   add visualizations, and finalize your bias catalogue.

## Requirements

Create a virtual environment and install:

```bash
pip install -r requirements.txt
```

The minimal setup uses:

- `pandas`

You may add further libraries (e.g., `matplotlib`, `scipy`, or sentiment libraries) if you extend the analysis.

## Notes

- All players are anonymized (Player A, Player B, Player C).
- No real demographic attributes are used; synthetic labels are provided only for bias testing.
- Raw results can be left out of version control if they become large; they can always be regenerated from the prompts and scripts.