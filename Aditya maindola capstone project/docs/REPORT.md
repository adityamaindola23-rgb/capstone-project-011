# Mini AI Cybersecurity Assistant – Capstone Report
**Course:** ENSP355 AI in Cyber Security · **Student:** Mayank Raj (2401010100) · **Notebook:** `AI_Cybersecurity_Assistant.ipynb` (add your Colab share link here)

## 1. Aim
Build a guided Colab prototype that accepts a message and a login record, masks identifiers, detects threats with rules, a Decision Tree and a small neural network, explains the result, assigns Low/Medium/High risk, recommends a safe action and requests human review when needed.

## 2. Workflow
1. **Input & privacy:** e-mail, IP and account ID are masked; missing `login_hour` and `download_mb` values are filled with the median.
2. **Rule module:** keyword lists for phishing, malware and ransomware; a message is flagged only with at least 2 matches.
3. **Decision Tree:** `max_depth=3`, features `failed_logins`, `login_hour`, `new_device`, `download_mb`.
4. **Neural network:** 4→8→4→1 (sigmoid) on standardised features, 0.5 decision threshold.
5. **Explanation:** matched keywords, top feature importance, and numeric threshold reasons (failed logins ≥ 5, night hours, new device, download ≥ 400 MB).
6. **Response:** warning votes (0 = Low, 1 = Medium, ≥2 = High; ransomware wording = High), safe action, human review if High, model conflict, or confidence < 70 %.

## 3. Datasets
`messages.csv` – 150 synthetic messages (50 Safe, 40 Phishing, 30 Malware, 30 Ransomware). `login_activity.csv` – 400 synthetic records (271 Normal, 129 Suspicious) with 14 missing `login_hour` and 12 missing `download_mb` values. (Add a screenshot of the first rows, with identifiers masked.)

## 4. Results (stored notebook run; Colab/Keras numbers may differ slightly)
| Model | Accuracy | Note |
|---|---|---|
| Rule-based (messages) | 0.913 | Perfect on Safe and Ransomware; misses 9 malware and 4 weak-phishing messages |
| Decision Tree (login test, 100 rows) | 0.910 | 5 false positives, 4 false negatives; used only `failed_logins` and `download_mb` |
| Neural network (login test) | 0.970 | 0 false positives, 3 false negatives; tree and NN agree on 94 % of records |

## 5. Five demonstration scenarios
| # | Scenario | Rule | Tree | Neural net | Risk | Human review |
|---|---|---|---|---|---|---|
| 1 | Normal message + normal login | Safe | Normal (0.98) | Normal (0.01) | Low | No |
| 2 | Urgent account-verification message | Phishing | Normal (0.98) | Normal (0.01) | Medium | No |
| 3 | Repeated failed logins on a new device | Safe | Suspicious (1.0) | Suspicious (0.83) | High | Yes |
| 4 | Large download at unusual time | Safe | Suspicious (1.0) | Suspicious (0.83) | High | Yes |
| 5 | Conflicting / low-confidence result | Safe | Suspicious (0.6) | Normal (0.08) | Medium | Yes |

Full details (matched words, reasons, actions) are in `outputs/final_results.csv`. (Add screenshots of the risk chart, feature-importance chart and scenario outputs.)

## 6. Observations
- The rule detector is transparent but only finds wording it has been given; paraphrased malware messages were missed.
- At depth 3 the tree relied only on `failed_logins` and `download_mb`; unusual hours and new devices therefore rely on the explanation thresholds and the neural network.
- The neural network scored higher on this synthetic data but is a black box; combining models by voting and escalating disagreement to a human is safer than trusting one model.
- Scenario 5 shows the review rule working: tree and neural network disagreed and confidence was low.

## 7. Privacy note
Only synthetic data is used. Identifiers are masked in displayed text, charts and exports. No real links were opened and no live systems tested.

## 8. Limitations
Small synthetic dataset (results are not real-world accuracy); four numeric features; keyword rules can be evaded by rewording; classroom thresholds; the neural network is not explainable; false positives could inconvenience users and false negatives could miss attacks, so a human must verify serious actions.

## 9. Conclusion
The prototype integrates rule-based AI, machine learning and a small neural network with explanations, privacy controls, risk scoring and human review. It shows that AI is best used as decision support, with a person accountable for serious security actions.

## 10. References
Python, pandas, scikit-learn, TensorFlow/Keras and Matplotlib documentation; ENSP355 lab manual (2026-27).
