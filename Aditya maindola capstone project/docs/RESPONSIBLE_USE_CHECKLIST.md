# Responsible-Use and Human-Review Checklist (one page)

**Project:** Mini AI Cybersecurity Assistant · **Student:** Mayank Raj (2401010100)

## A. Data and privacy
- [x] Only synthetic / sanitised data is used (`data/*.csv`); no institutional or personal data.
- [x] E-mail, IP address and account ID are masked before display, charts, screenshots and CSV export.
- [x] Missing values are handled without exposing identifiers.
- [x] Raw identifiers are not written to `outputs/`.

## B. Safe lab practice
- [x] No suspicious links opened (example links use `hxxp://example.invalid`).
- [x] No malware executed, no network scanning, no live accounts tested.
- [x] No confidential data uploaded to Google Colab.

## C. Model use
- [x] Rule, Decision Tree and neural-network outputs are compared, not trusted individually.
- [x] Explanations show matched keywords, feature importance and numeric thresholds.
- [x] Model limits are stated: small synthetic data, 4 numeric features, keyword rules can be evaded.

## D. Alert content (every alert contains four fields)
1. Risk level (Low / Medium / High)  2. Reason / explanation  3. Recommended safe action  4. Human-review status

## E. Human-review rule
Send to a human analyst when **any** is true:
- Risk is **High**
- Decision Tree and neural network **disagree** (conflict)
- Either model's confidence is **below 70 %** (low confidence)
- Message is classed as **Ransomware** (always High)

## F. Prohibited automatic actions
The assistant must **not** automatically block users, delete data, disable accounts or contact third parties.
Only an authorised human may approve such actions.

**Signed:** ____________________  **Date:** ____________
