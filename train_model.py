import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

# Load dataset
df = pd.read_csv("dataset/final_dataset.csv")

# Show first 5 rows
print("Original Dataset")
print(df.head()) 

# Keep only required columns
df = df[["subject", "body", "label"]]
print("\nAfter selecting columns")
print(df.head())

# Remove rows with missing values
df.dropna(inplace=True)
print("\nAfter removing missing values")
print(df.head())

# Combine subject and body into one text column
df["text"] = df["subject"] + " " + df["body"]
print("\nAfter creating text column")
print(df[["subject", "body", "text"]].head())

# Keep only text and label
df = df[["text", "label"]]

# Features (Email Text)
X = df["text"]

# Target (0 = Safe, 1 = Phishing)
y = df["label"]

# Split dataset into training and testing
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Convert text into numerical features
vectorizer = TfidfVectorizer(stop_words="english", max_features=5000)

X_train = vectorizer.fit_transform(X_train)
X_test = vectorizer.transform(X_test)

print("X_train shape:", X_train.shape)
print("X_test shape:", X_test.shape)

print("Training Samples:", X_train.shape)
print("Testing Samples:", X_test.shape)

print("\nFinal Dataset")
print(df.head())

# Show number of rows and columns
print("\nShape:")
print(df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nLabel Counts:")
print(df["label"].value_counts())

print("\nUnique Labels:")
print(df["label"].unique())

# Train model
model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

# Predict
y_pred = model.predict(X_test)

# Results
print("Accuracy:", accuracy_score(y_test, y_pred))
print(classification_report(y_test, y_pred))

import joblib

# Save model
joblib.dump(model, "models/phishing_detector.pkl")

# Save vectorizer
joblib.dump(vectorizer, "models/tfidf_vectorizer.pkl")

print("Model saved successfully!")




