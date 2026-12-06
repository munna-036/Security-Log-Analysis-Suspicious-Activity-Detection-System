import pandas as pd

df = pd.read_csv("logs/security_logs.csv")
df["timestamp"] = pd.to_datetime(df["timestamp"])

alerts = []

for user in df["username"].unique():

    user_logs = df[df["username"] == user]

    failed = user_logs[user_logs["status"] == "failed"]

    if len(failed) >= 5:

        alerts.append({
            "rule": "Repeated Failed Logins",
            "user": user,
            "severity": "High",
            "evidence": f"{len(failed)} failed login attempts"
        })

print("ALERTS")

for alert in alerts:
    print(alert)
