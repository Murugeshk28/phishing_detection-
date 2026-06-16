import re

def detect_phishing(url):
    phishing_patterns = [
        r"@",                              # @ symbol
        r"\d{1,3}(\.\d{1,3}){3}",          # IP address
        r"bit\.ly|tinyurl|t\.co",          # URL shorteners
        r"login|verify|secure|account",    # suspicious words
    ]

    for pattern in phishing_patterns:
        if re.search(pattern, url.lower()):
            return "⚠️ Phishing URL Detected"

    return "✅ This URL is Safe"


# Main Program
print("----- Phishing Detection Tool -----")
url = input("Enter the URL to check: ")
result = detect_phishing(url)
print(result)