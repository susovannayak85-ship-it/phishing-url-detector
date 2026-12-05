import re
from urllib.parse import urlparse

def extract_url_features(url: str) -> dict:
    """Extracts lexical security features from a URL."""
    parsed = urlparse(url)
    domain = parsed.netloc

    return {
        "url_length": len(url),
        "dot_count": domain.count("."),
        "has_at_symbol": 1 if "@" in url else 0,
        "has_hyphen_in_domain": 1 if "-" in domain else 0,
        "uses_https": 1 if parsed.scheme == "https" else 0,
        "has_ip_address": 1 if re.match(r"^\d{1,3}(\.\d{1,3}){3}$", domain) else 0,
    }

def check_url_risk(url: str) -> str:
    features = extract_url_features(url)
    risk_score = 0

    if features["url_length"] > 75:
        risk_score += 1
    if features["has_at_symbol"] or features["has_ip_address"]:
        risk_score += 2
    if features["has_hyphen_in_domain"]:
        risk_score += 1
    if not features["uses_https"]:
        risk_score += 1

    if risk_score >= 2:
        return f"HIGH RISK (Score: {risk_score}) - Potential Phishing URL"
    return f"LOW RISK (Score: {risk_score}) - Looks Safe"

if _name_ == "_main_":
    sample_urls = [
        "https://cgu-odisha.ac.in",
        "http://192.168.1"
    ]
    for link in sample_urls:
        print(f"{link} -> {check_url_risk(link)}")
