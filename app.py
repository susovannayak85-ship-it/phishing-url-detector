from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
import pandas as pd
from detector import extract_url_features
from ml_detector import build_and_evaluate_model

app = FastAPI(title="Phishing URL Detector API")

# Train the Random Forest model once when the server starts
model = build_and_evaluate_model()

class URLRequest(BaseModel):
    url: str

@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <html>
      <head><title>Phishing URL Detector</title></head>
      <body style="font-family: Arial; max-width: 600px; margin: 50px auto;">
        <h2>Phishing URL Detector (ML + Security)</h2>
        <p>Enter a URL below to check its phishing risk in real time:</p>
        <input id="urlInput" type="text" placeholder="https://example.com" style="width: 75%; padding: 8px;" />
        <button onclick="checkUrl()" style="padding: 8px 16px;">Analyze</button>
        <h3 id="result" style="margin-top: 20px;"></h3>
        <script>
          async function checkUrl() {
            const url = document.getElementById('urlInput').value;
            const res = await fetch('/predict', {
              method: 'POST',
              headers: {'Content-Type': 'application/json'},
              body: JSON.stringify({url: url})
            });
            const data = await res.json();
            document.getElementById('result').innerText = 
              ${data.status} (Phishing Risk: ${data.phishing_probability}%);
          }
        </script>
      </body>
    </html>
    """

@app.post("/predict")
def predict(request: URLRequest):
    features_df = pd.DataFrame([extract_url_features(request.url)])
    prediction = int(model.predict(features_df)[0])
    probability = round(float(model.predict_proba(features_df)[0][1]) * 100, 1)

    return {
        "url": request.url,
        "status": "PHISHING (HIGH RISK)" if prediction == 1 else "LEGITIMATE (SAFE)",
        "phishing_probability": probability
    }
