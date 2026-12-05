import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from detector import extract_url_features

# Sample labeled dataset (0 = Legitimate, 1 = Phishing)
DATA = [
    ("https://cgu-odisha.ac.in", 0),
    ("https://google.com", 0),
    ("https://github.com", 0),
    ("https://iitbbs.ac.in", 0),
    ("https://nitrkl.ac.in", 0),
    ("https://python.org", 0),
    ("http://192.168.1", 1),
    ("http://secure-login-paypal-account-update-verify.com", 1),
    ("http://secure-portal.xyz", 1),
    ("http://103.45.22", 1),
    ("http://hdfc-netbanking-verification-required-now.info", 1),
    ("http://login-check.net", 1),
]

def build_and_evaluate_model():
    feature_rows = []
    labels = []
    for url, label in DATA:
        feature_rows.append(extract_url_features(url))
        labels.append(label)

    df = pd.DataFrame(feature_rows)
    X_train, X_test, y_train, y_test = train_test_split(
        df, labels, test_size=0.25, random_state=42
    )

    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    preds = model.predict(X_test)
    print(f"Validation Accuracy: {accuracy_score(y_test, preds) * 100:.2f}%\n")
    return model

def predict_url(model, url: str):
    features_df = pd.DataFrame([extract_url_features(url)])
    prediction = model.predict(features_df)[0]
    probability = model.predict_proba(features_df)[0][1] * 100

    status = "PHISHING (HIGH RISK)" if prediction == 1 else "LEGITIMATE (SAFE)"
    print(f"URL: {url}")
    print(f"Prediction: {status} | Phishing Probability: {probability:.1f}%\n")

if _name_ == "_main_":
    clf = build_and_evaluate_model()

    test_links = [
        "https://linkedin.com",
        "http://198.51.100"
    ]
    for link in test_links:
        predict_url(clf, link)
