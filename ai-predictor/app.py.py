from flask import Flask, request, render_template_string
from collections import defaultdict
import os

app = Flask(__name__)
pattern_length = 10

HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>AI Predictor</title>
</head>
<body>
    <h2>AI Predictor (Pattern = 10)</h2>
    <form method="POST" action="/predict">
        <input name="pattern" placeholder="Enter 10 values separated by space" size="60">
        <button type="submit">Predict</button>
    </form>
    <h3>{{ result }}</h3>
</body>
</html>
"""

def load_data():
    file_path = os.path.join(os.path.dirname(__file__), "data.txt")
    if not os.path.exists(file_path):
        return []
    with open(file_path, "r") as f:
        return [line.strip().lower() for line in f.readlines()]

def build_patterns(data):
    patterns = defaultdict(list)
    for i in range(len(data) - pattern_length):
        pattern = tuple(data[i:i+pattern_length])
        next_value = data[i+pattern_length]
        patterns[pattern].append(next_value)
    return patterns

@app.route("/", methods=["GET"])
def home():
    return render_template_string(HTML_PAGE, result="")

@app.route("/predict", methods=["POST"])
def predict():
    data = load_data()
    patterns = build_patterns(data)

    user_input = request.form.get("pattern", "")
    user_pattern = tuple(user_input.lower().split())

    if len(user_pattern) != pattern_length:
        return render_template_string(HTML_PAGE, result="Enter exactly 10 values")

    if user_pattern in patterns:
        results = patterns[user_pattern]
        big_count = results.count("big")
        small_count = results.count("small")
        total = len(results)

        result = f"Big: {round(big_count/total*100,2)}% | Small: {round(small_count/total*100,2)}% | Matches: {total}"
    else:
        result = "Pattern not found"

    return render_template_string(HTML_PAGE, result=result)

if __name__ == "__main__":
    app.run(debug=True)