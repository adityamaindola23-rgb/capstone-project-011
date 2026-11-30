[README.md](https://github.com/user-attachments/files/35594167/README.md)

# Mini AI Cybersecurity Assistant
**ENSP355 – AI in Cyber Security · Capstone · K.R. Mangalam University** · Author: Aditya maindola (2401010011)

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/YOUR-USERNAME/ai-cybersecurity-assistant/blob/main/AI_Cybersecurity_Assistant.ipynb)

A guided Google Colab notebook that combines rule-based AI, a Decision Tree, a small neural network, explanations,
privacy masking, risk scoring and human review into one workflow. **Synthetic data only.**

## Workflow
`Input & privacy masking → Rule detector → Decision Tree → Neural network → Explanation → Risk / action / human review`

| Module | What it does |
|---|---|
| Privacy | Masks e-mail, IPv4 and account IDs; fills missing values |
| Rule detector | Phishing / malware / ransomware keywords (≥ 2 matches needed to flag) |
| Decision Tree | 4 login features → Normal / Suspicious + confidence |
| Neural network | 4 → 8 → 4 → 1 (sigmoid) on scaled features |
| Response | Votes → Low / Medium / High, safe action, human-review flag |

Human review is requested for **High risk**, **model conflict**, or **confidence < 70 %**. The assistant never blocks or deletes anything automatically.

## Repository contents
```
AI_Cybersecurity_Assistant.ipynb   executed notebook (all outputs visible)
data/messages.csv                  150 synthetic messages (Safe/Phishing/Malware/Ransomware)
data/login_activity.csv            400 synthetic login records (4 features + label, some missing values)
outputs/final_results.csv          final combined result table (5 scenarios, masked identifiers)
outputs/risk_category_chart.png    risk + category chart
outputs/feature_importance.png     Decision Tree feature importance
outputs/nn_loss.png                neural-network loss curve
docs/REPORT.md                     report (workflow, observations, limitations, privacy, conclusion)
docs/SLIDES.md                     5-slide demo outline (3 minutes)
docs/RESPONSIBLE_USE_CHECKLIST.md  one-page responsible-use & human-review checklist
docs/CONTRIBUTION_STATEMENT.md     individual contribution template
make_data.py                       regenerates the two synthetic CSVs
```

## Run it
**Google Colab (recommended):** click the badge above (after replacing `YOUR-USERNAME`), then *Runtime → Run all*.
The notebook clones this repo to get `data/` if the files are not present. Colab has TensorFlow, so the neural network uses Keras.

**Locally:**
```
pip install -r requirements.txt
python make_data.py            # optional – regenerate data
jupyter notebook AI_Cybersecurity_Assistant.ipynb
```

## Sample results (seed 42)
Rule detector 0.91 · Decision Tree 0.91 · Neural network 0.97 (stored outputs use the scikit-learn MLP fallback;
Keras numbers on Colab will differ slightly). Accuracy is on synthetic data and is **not** real-world performance.

## Safe-use note
Use only the supplied synthetic data. Do not open suspicious links, run malware, scan networks, test live accounts or upload
confidential data. All model outputs are decision support; serious actions need authorised human verification.
