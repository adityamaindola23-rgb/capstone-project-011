# 5-Slide Demo Outline (3 minutes)

**Slide 1 – Problem & goal (30 s)**: Phishing, malware and suspicious logins overwhelm analysts. Goal: a small assistant that combines rule-based AI, a Decision Tree and a neural network, explains itself, protects privacy and keeps a human in control.

**Slide 2 – Architecture (30 s)**: Show the 6-step flow: Input & privacy → Rules → Decision Tree → Neural network → Explanation → Response. Mention synthetic data only.

**Slide 3 – Models & results (40 s)**: Table: Rule 0.91 · Tree 0.91 · NN 0.97 (update with your Colab run). Show feature-importance chart (failed_logins, download_mb). Point: tree = explainable, NN = flexible, rules = transparent.

**Slide 4 – Live demo of 5 scenarios (50 s)**: Run scenarios 1–5 and show `final_results.csv` + risk chart. Highlight: #2 phishing → Medium; #3 and #4 → High + review; #5 conflict → human review.

**Slide 5 – Responsible use & limits (30 s)**: Masking, human-review rule (High / conflict / <70 % confidence), no automatic blocking. Limits: small synthetic data, keyword evasion, black-box NN. Future: real datasets, SHAP, more features.
