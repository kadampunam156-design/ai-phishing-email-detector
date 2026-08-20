
import streamlit as st
import joblib

from url_features import extract_urls, analyze_url


# -----------------------------
# Load model
# -----------------------------

model = joblib.load("models/phishing_detector.pkl")
vectorizer = joblib.load("models/tfidf_vectorizer.pkl")


# -----------------------------
# Page configuration
# -----------------------------

st.set_page_config(
    page_title="AI Phishing Detector",
    page_icon="🛡️",
    layout="wide"
)


# -----------------------------
# Header
# -----------------------------

st.title("🛡️ AI Phishing Email Detector")

st.write(
    "Analyze emails and detect potential phishing attempts "
    "using Machine Learning and URL analysis."
)

st.divider()


# -----------------------------
# Email input
# -----------------------------

email = st.text_area(
    "📧 Enter Email",
    height=300,
    placeholder="Paste the complete email here..."
)


# -----------------------------
# Analyze button
# -----------------------------

if st.button("🔍 Analyze Email", type="primary"):

    if not email.strip():

        st.warning("Please enter an email first.")

    else:

        # ML prediction
        email_vector = vectorizer.transform([email])

        prediction = model.predict(email_vector)[0]

        probability = model.predict_proba(email_vector)[0]

        safe_probability = probability[0] * 100
        phishing_probability = probability[1] * 100


        # -----------------------------
        # Prediction result
        # -----------------------------

        st.subheader("📊 Detection Result")

        if prediction == 1:

            st.error("🚨 PHISHING EMAIL")

            st.metric(
                "Phishing Confidence",
                f"{phishing_probability:.2f}%"
            )

        else:

            st.success("✅ SAFE EMAIL")

            st.metric(
                "Safe Confidence",
                f"{safe_probability:.2f}%"
            )


        # -----------------------------
        # URL analysis
        # -----------------------------

        urls = extract_urls(email)

        st.subheader("🔗 URL Analysis")

        if not urls:

            st.info("No URLs found in this email.")

        else:

            for url in urls:

                result = analyze_url(url)

                st.write(f"**URL:** `{url}`")

                st.write(
                    f"Risk Count: **{result['risk_count']}**"
                )

                for reason in result["reasons"]:

                    st.write(f"✔ {reason}")

                if result["risk_count"] >= 3:

                    st.error("🔴 HIGH RISK")

                elif result["risk_count"] > 0:

                    st.warning("🟠 SUSPICIOUS")

                else:

                    st.success("🟢 LOW RISK")

                st.divider()


        # -----------------------------
        # Recommendation
        # -----------------------------

        st.subheader("💡 Recommendation")

        if prediction == 1:

            st.error(
                "Do NOT click links or open attachments "
                "from this email. Report it as phishing."
            )

        else:

            st.success(
                "This email appears to be legitimate, "
                "but always verify suspicious links manually."
            )
            
# streamlit run app.py             