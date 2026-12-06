import pandas as pd

df = pd.read_csv("logs/security_logs.csv")

df["timestamp"] = pd.to_datetime(df["timestamp"])
df["username"] = df["username"].astype(str)
df["source_ip"] = df["source_ip"].astype(str)
df["event_type"] = df["event_type"].astype(str)
df["status"] = df["status"].astype(str)

print("Normalized Logs")
print(df)

print("\nData Types")
print(df.dtypes)
