
import pandas as pd

# Load dataset
df = pd.read_csv("dataset/safe_emails")

# Sirf ham messages lo
df = df[df["Category"] == "ham"].copy()

# Project ke format me convert
df["subject"] = "General Communication"
df["body"] = df["Message"]
df["label"] = 0

# Required columns
df = df[["subject", "body", "label"]]

# Save
df.to_csv("dataset/safe_emails",index=False)

print(df.head())
print("\nLabel Count:")
print(df["label"].value_counts())
print("\nTotal Safe Emails:", len(df))