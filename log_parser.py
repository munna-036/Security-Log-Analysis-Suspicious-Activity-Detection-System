import pandas as pd

file = "logs/security_logs.csv"

df = pd.read_csv(file)

print("Total Logs:", len(df))
print("\nLog Data:")
print(df)

print("\nColumns:")
print(df.columns)
