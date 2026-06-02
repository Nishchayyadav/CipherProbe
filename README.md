# CipherProbe

## Overview

This project studies whether machine learning models can learn the behavior of reduced-round block ciphers.

We train models to approximate the mapping between plaintext and ciphertext for different numbers of rounds and analyze how learnability degrades as the cipher becomes more complex. 

The main experiments are conducted on the SIMON cipher, with additional comparisons using PRESENT.

## Experimental Results

<table>
<tr>
<td align="center">
<img src="outputs/plots/simon_basic/accuracy_vs_rounds.png" width="450"><br>
<i>SIMON Baseline Accuracy</i>
</td>

<td align="center">
<img src="outputs/plots/simon_basic/mi_vs_rounds.png" width="450"><br>
<i>SIMON Mutual Information</i>
</td>
</tr>

<tr>
<td align="center">
<img src="outputs/plots/simon_partial/accuracy_vs_rounds.png" width="450"><br>
<i>Partial Output Learning</i>
</td>

<td align="center">
<img src="outputs/plots/present_basic/accuracy_vs_rounds.png" width="450"><br>
<i>PRESENT Cipher Accuracy</i>
</td>
</tr>
</table>


## How to Run

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run Experiments

You can execute the experiments using either of the following methods:

**Option A: Use the Jupyter Notebook (Recommended)**
```bash
experiments/experiment_notebook.ipynb
```

**Option B: Run the Python Script**
```bash
python experiments/run_experiments.py
```


## Outputs

All generated outputs from the experiments are stored in the `outputs/` directory.

### Plots
**Location:** `outputs/plots/`
Contains accuracy, Hamming distance, and mutual information plots for all experiments.

### Results
**Location:** `outputs/results/`
Contains JSON files with raw experiment results.


## Project Structure

```text
AC-Project/
│
├── cipher/        # Cipher implementations (SIMON, PRESENT)
├── data/          # Dataset generation
├── models/        # ML models (Logistic, MLP, CNN, MINE)
├── experiments/   # Experiment pipeline and notebook
├── utils/         # Evaluation metrics
│
├── outputs/
│   ├── plots/     # Generated plots
│   └── results/   # JSON results
│
├── report/        # Final report (LaTeX + PDF)
├── config.py      # Experiment configuration
├── requirements.txt
└── README.md
```

## Experiments Covered

*   **Baseline learning (SIMON):** Testing standard learnability across rounds.
*   **Training on one key, testing on another:** Evaluating if models learn key-specific or structural properties.
*   **Learning partial output bits:** Assessing if subsets of the ciphertext retain structure longer.
*   **Comparison between SIMON and PRESENT:** Analyzing how different cipher architectures affect learnability.
*   **Mutual Information estimation (MINE):** Quantifying statistical dependence between plaintext and ciphertext.


## Notes

*   A fixed key is used during training to ensure consistency across baseline experiments.
*   Each round configuration is trained independently with its own model.
*   All reported results and metrics are evaluated strictly on unseen test data to measure true generalization.