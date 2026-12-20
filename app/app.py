import os
import sys
import joblib
import pandas as pd
from flask import Flask, request, render_template_string

# Find the project folder, so files load no matter where you run from
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(os.path.join(ROOT, "src"))   # lets us import features.py
from features import extract_features

model = joblib.load(os.path.join(ROOT, "model.pkl"))  # load once, at startup
app = Flask(__name__)

# HTML template: {{ ... }} is filled in with Python values, {% if %} is a condition
PAGE = """
<!doctype html>
<html>
<head>
  <title>Malicious URL Detector</title>
  <style>
    body { font-family: -apple-system, sans-serif; max-width: 600px; margin: 60px auto; padding: 0 20px; }
    input { width: 100%; padding: 10px; font-size: 16px; box-sizing: border-box; }
    button { margin-top: 10px; padding: 10px 20px; font-size: 16px; cursor: pointer; }
    .result { margin-top: 20px; padding: 15px; border-radius: 8px; font-size: 18px; }
    .safe { background: #d4edda; } .bad { background: #f8d7da; }
  </style>
</head>
<body>
  <h1>Malicious URL Detector</h1>
  <form method="post">
    <input name="url" placeholder="Paste a URL, e.g. paypal-login.verify-account.xyz" value="{{ url or '' }}">
    <button type="submit">Check</button>
  </form>
  {% if result %}
    <div class="result {{ 'safe' if result == 'benign' else 'bad' }}">
      Verdict: <b>{{ result }}</b> ({{ confidence }}% confident)
    </div>
  {% endif %}
</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def home():
    url = result = confidence = None
    if request.method == "POST":                 # the form was submitted
        url = request.form.get("url", "").strip()
        if url:
            X = pd.DataFrame([extract_features(url)])          # same 13 numbers as training
            result = model.predict(X)[0]                         # e.g. "phishing"
            confidence = round(model.predict_proba(X).max() * 100, 1)
    return render_template_string(PAGE, url=url, result=result, confidence=confidence)


if __name__ == "__main__":
    app.run(debug=True, port=5001)   # 5001 because macOS uses 5000 for AirPlay
