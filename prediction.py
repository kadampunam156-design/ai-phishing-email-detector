import joblib

from url_features import extract_urls, analyze_url

# Load saved model and vectorizer
model = joblib.load("models/phishing_detector.pkl")
vectorizer = joblib.load("models/tfidf_vectorizer.pkl")


# New email
print("email must be end with END")
print("enter email: ")
email_lines = []

while True:
    line = input()
    if line == "END":
        break
    email_lines.append(line)

email = "\n".join(email_lines)

urls = extract_urls(email)

url_risk = 0

if urls:
    print("\n🔗 URL Analysis")
    print("-" * 30)

    for url in urls:
        result = analyze_url(url)

        print("URL:", result["url"])
        print("Risk Count:", result["risk_count"])
        print("Status:", result["risk_level"])

        print("Reasons:")
        for reason in result["reasons"]:
            print("✔", reason)

        print("-" * 30)

        url_risk += result["risk_count"]

else:
    # Default result when no URL is found
    result = {
        "risk_count": 0,
        "risk_level": "SAFE",
        "reasons": ["No URLs detected in the email."]
    }

    print("\n🔗 URL Analysis")
    print("-" * 30)
    print("No URLs found")
    print("Risk Count:", result["risk_count"])
    print("Status:", result["risk_level"])

    print("\nReasons:")
    for reason in result["reasons"]:
        print("✔", reason)


# Convert text into numbers
email_vector = vectorizer.transform([email])


# Predict
prediction = model.predict(email_vector)


# Result
if prediction[0] == 1 or url_risk >= 1:
    print("\nPrediction : 🚨 PHISHING")
else:
    print("\nPrediction : ✅ SAFE")


probability = model.predict_proba(email_vector)

safe = probability[0][0] * 100
phishing = probability[0][1] * 100

print("\n📊 Confidence")
print("-" * 30)
print(f"Safe      : {safe:.2f}%")
print(f"Phishing  : {phishing:.2f}%")

if prediction[0] == 1 or url_risk >= 1:
    print("\nRecommendation:")
    print("Do NOT click any links.")
    print("Report this email as phishing.")
else:
    print("\nRecommendation:")
    print("No obvious phishing indicators detected.")