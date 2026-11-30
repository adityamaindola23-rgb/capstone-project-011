"""Generates the two SYNTHETIC datasets used by the notebook (no real people, links or malware).
Run:  python make_data.py     -> data/messages.csv, data/login_activity.csv
"""
import numpy as np, pandas as pd
rng = np.random.default_rng(42)

def acc(): return f"ACC-{rng.integers(100000, 999999)}"
def ip():  return f"{rng.integers(11,223)}.{rng.integers(0,255)}.{rng.integers(0,255)}.{rng.integers(1,254)}"
def mail(): return f"{rng.choice(['sam','priya','admin','hr','it.help','ravi'])}{rng.integers(1,99)}@example.com"

SAFE = ["Hi team, the meeting notes are attached for your reference. See you at 3 PM.",
 "Reminder: the library will close early on Friday. Contact {m} for questions.",
 "Your lab report has been graded. Marks are visible on the student portal.",
 "Lunch order for tomorrow: please reply to {m} with your choice.",
 "Project review moved to Monday 10 AM. Room details are on the notice board.",
 "Urgent: the printer on floor 2 is out of paper, please refill when possible.",
 "Class notes for Unit 3 uploaded. Account for any missing diagrams in the next session.",
 "Happy birthday! The team has a small celebration planned at 4 PM."]
PHISH = ["URGENT: Your account {a} will be suspended. Verify your password now at hxxp://example.invalid/verify",
 "Security alert from {m}: confirm your login and OTP to avoid account expiry. Click the link below.",
 "Dear customer, your bank account is locked. Click here to verify your password immediately.",
 "Final notice: your mailbox will expire today. Login and confirm your account details to keep access.",
 "We detected a sign-in from {i}. Verify your account password urgently or it will be suspended.",
 "Please confirm your bank OTP to receive your refund. Click the secure link."]
PHISH_WEAK = ["Please check your inbox, there is a new notice about your login.",
 "Kindly review the attached notice about your bank statement."]
MAL = ["Download and install the attachment to view the invoice. Enable macro to continue.",
 "Free software crack available. Download the .exe and install it now.",
 "Important: run the attached update.exe to fix your computer. Update required immediately.",
 "Your document is attached. Enable macros and install the viewer to open the file.",
 "This attachment contains a keylogger-free tool, just install and run it.",]
RANS = ["Your files are encrypted. Pay 0.5 bitcoin to the wallet to decrypt your data.",
 "All files locked! Send payment in bitcoin to restore your files, otherwise they are deleted.",
 "We have encrypted your server. Ransom must be paid in bitcoin within 48 hours.",
 "Your data is encrypted. Pay the ransom to receive the key and decrypt your files.",]

rows = []
def add(tpls, cat, n):
    for _ in range(n):
        t = rng.choice(tpls).format(m=mail(), a=acc(), i=ip())
        if rng.random() < 0.25: t += f" Ref: {acc()}"
        rows.append((t, cat))
add(SAFE, "Safe", 50); add(PHISH, "Phishing", 36); add(PHISH_WEAK, "Phishing", 4)
add(MAL, "Malware", 30); add(RANS, "Ransomware", 30)
msgs = pd.DataFrame(rows, columns=["message", "category"]).sample(frac=1, random_state=1).reset_index(drop=True)
msgs.insert(0, "msg_id", [f"M{i:03d}" for i in range(1, len(msgs) + 1)])
msgs.to_csv("data/messages.csv", index=False)

N = 400
recs = []
for _ in range(N):
    sus = rng.random() < 0.30
    if not sus:
        failed = int(min(rng.poisson(0.6) + (rng.random() < 0.05) * 3, 4))
        hour = int(np.clip(rng.normal(13, 3.5), 6, 21)); nd = int(rng.random() < 0.08)
        dl = float(np.clip(rng.lognormal(3.8, 0.7), 1, 250))
        if rng.random() < 0.06:               # travelling employee: looks odd but is legitimate
            hour, nd, dl = int(rng.choice([22, 23, 5])), 1, float(rng.uniform(80, 200))
    else:
        kind = rng.choice(["brute", "exfil", "takeover"])
        night = int(rng.choice([0, 1, 2, 3, 4, 22, 23]))
        if kind == "brute":  failed, hour, nd, dl = int(rng.integers(5, 13)), int(rng.integers(0, 24)), int(rng.random() < .7), float(rng.lognormal(3.8, .6))
        elif kind == "exfil": failed, hour, nd, dl = int(rng.integers(0, 3)), night if rng.random() < .6 else int(rng.integers(8, 19)), int(rng.random() < .3), float(rng.uniform(400, 1500))
        else:                 failed, hour, nd, dl = int(rng.integers(2, 7)), night, 1, float(rng.uniform(100, 500))
        if rng.random() < 0.08:               # stealthy attacker blending in
            failed, hour, nd, dl = 1, int(rng.integers(9, 18)), 0, float(rng.uniform(60, 180))
    recs.append((failed, hour, nd, round(dl, 1), ip(), acc(), "Suspicious" if sus else "Normal"))
login = pd.DataFrame(recs, columns=["failed_logins", "login_hour", "new_device", "download_mb", "ip_address", "account_id", "label"])
for col in ["download_mb", "login_hour"]:                       # realistic missing values to clean
    login.loc[rng.random(N) < 0.04, col] = np.nan
login.insert(0, "record_id", [f"L{i:03d}" for i in range(1, N + 1)])
login.to_csv("data/login_activity.csv", index=False)
print(msgs.category.value_counts().to_dict(), login.label.value_counts().to_dict(), login.isna().sum().to_dict())
