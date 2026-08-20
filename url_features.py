
import re

from urllib.parse import urlparse
from rapidfuzz import fuzz
from trusted_domains import TRUSTED_DOMAINS

# Extract URLs from email text
def extract_urls(text):
    url_pattern = r'https?://[^\s]+'
    urls = re.findall(url_pattern, text)

    return urls


# Check if URL contains IP address
def has_ip_address(url):
    ip_pattern = r'\d+\.\d+\.\d+\.\d+'

    if re.search(ip_pattern, url):
        return 1

    return 0


# Check suspicious words in URL
def suspicious_words(url):

    words = [
        "login",
        "verify",
        "update",
        "secure",
        "account",
        "password",
        "bank"
        "suspend"
    ]

    for word in words:
        if word in url.lower():
            return 1

    return 0


# Calculate URL length
def url_length(url):
    print("URL length:", len(url))

    if len(url) > 50:
        return 1

    return 0

def detect_fake_domain(url):

    # Extract domain
    domain = urlparse(url).netloc.lower()

    # Remove www.
    if domain.startswith("www."):
        domain = domain[4:]

    best_match = None
    highest_score = 0

    # Compare with trusted domains
    for trusted in TRUSTED_DOMAINS:

        score = fuzz.ratio(domain, trusted)

        if score > highest_score:
            highest_score = score
            best_match = trusted

    # Same domain → not fake
    if domain == best_match:
        return None

    # Very similar → suspicious
    if highest_score >= 90:
        return {
            "domain": domain,
            "matched_domain": best_match,
            "similarity": highest_score
        }

    return None

def risk_level(risk):

    if risk >= 3:
        return "🔴 HIGH RISK"

    elif risk == 2:
        return "🟠 MEDIUM RISK"

    elif risk == 1:
        return "🟡 LOW RISK"

    else:
        return "🟢 SAFE"

# Main URL analysis function
def analyze_url(url):

    risk = 0
    reasons = []

    if has_ip_address(url):
        risk += 1
        reasons.append("IP address used")

    if suspicious_words(url):
        risk += 1
        reasons.append("Suspicious keyword found")

    if url_length(url):
        risk += 1
        reasons.append("Long URL")

    fake = detect_fake_domain(url)

    if fake:
        risk += 1
        reasons.append(
            f"Possible fake domain (looks like {fake['matched_domain']})"
        )

    return {
    "url": url,
    "risk_count": risk,
    "risk_level": risk_level(risk),
    "reasons": reasons
    }

# Testing
if __name__ == "__main__":

    print("email must be end with END")
    print("enter Email:")

    lines = []

    while True:
        line = input()

        if line == "END":
            break

        lines.append(line)

    email = "\n".join(lines)

    urls = extract_urls(email)

    if not urls:
        print("No URLs found")

    else:

        for url in urls:
            result = analyze_url(url)
       
            print("\n🔗 URL Analysis")
            print("-" * 30)

            print("\nReasons:")

            for reason in result["reasons"]:
                print("✔", reason)