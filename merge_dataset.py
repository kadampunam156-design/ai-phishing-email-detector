
import pandas as pd
 #load phishing emails
phishing = pd.read_csv("dataset/synthetic_emails.csv.csv")

#load legitimate emails
legitimate = pd.read_csv("dataset/safe_emails.csv")

print("phishing dataset:")
print(phishing["label"].value_counts())

print("\nLegitimate dataset:")
print(legitimate["label"].value_counts())

# Merge both datasets
final_df = pd.concat(
    [phishing, legitimate],
    ignore_index=True
)

# Shuffle dataset
final_df = final_df.sample(
    frac=1,
    random_state=42
).reset_index(drop=True)


# Save final dataset
final_df.to_csv(
    "dataset/final_dataset.csv",
    index=False
)


print("\nFinal Dataset Labels:")
print(final_df["label"].value_counts())

print("\nFinal Shape:")
print(final_df.shape)

print("\nFirst 5 rows:")
print(final_df.head())