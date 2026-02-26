from flask import Flask, request, render_template_string
from collections import defaultdict
import os

app = Flask(__name__)
pattern_length = 10

# ===== HTML Page =====
HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>AI Predictor</title>
    <style>
        body { font-family: Arial, sans-serif; background: #f5f5f5; text-align: center; padding: 50px; }
        input { padding: 8px; width: 400px; margin-right: 10px; }
        button { padding: 8px 15px; }
        h2 { color: #333; }
        h3 { color: #007BFF; margin-top: 20px; }
    </style>
</head>
<body>
    <h2>AI Predictor (Pattern = {{ pattern_length }})</h2>
    <form method="POST" action="/predict">
        <input name="pattern" placeholder="10 values type karo, space se separate" size="60">
        <button type="submit">Predict</button>
    </form>
    <h3>{{ result }}</h3>
</body>
</html>
"""

# ===== Load Data =====
def load_data():
    file_path = os.path.join(os.path.dirname(__file__), "data.txt")
    if not os.path.exists(file_path):
        return []
    with open(file_path, "r") as f:
        return [line.strip().lower() for line in f.readlines()]

# ===== Build Patterns =====
def build_patterns(data):
    patterns = defaultdict(list)
    for i in range(len(data) - pattern_length):
        pattern = tuple(data[i:i+pattern_length])
        next_value = data[i+pattern_length]
        patterns[pattern].append(next_value)
    return patterns

# ===== Home Route =====
@app.route("/", methods=["GET"])
def home():
    return render_template_string(HTML_PAGE, result="", pattern_length=pattern_length)

# ===== Predict Route =====
@app.route("/predict", methods=["POST"])
def predict():
    data = load_data()
    patterns = build_patterns(data)

    user_input = request.form.get("pattern", "").strip()
    user_pattern = tuple(user_input.lower().split())

    if len(user_pattern) != pattern_length:
        return render_template_string(HTML_PAGE, result="Kripya exactly 10 values type karein", pattern_length=pattern_length)

    if user_pattern in patterns:
        results = patterns[user_pattern]
        big_count = results.count("big")
        small_count = results.count("small")
        total = len(results)
        result = f"Big: {round(big_count/total*100,2)}% | Small: {round(small_count/total*100,2)}% | Matches: {total}"
    else:
        result = "Pattern not found"

    return render_template_string(HTML_PAGE, result=result, pattern_length=pattern_length)

# ===== Run App =====
if __name__ == "__main__":
    app.run(debug=True)
