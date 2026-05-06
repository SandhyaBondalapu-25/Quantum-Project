from flask import Flask, render_template, request, flash, redirect, url_for
import numpy as np
import joblib
from qiskit_machine_learning.algorithms.classifiers import VQC

# ---------------------------
# Initialize Flask App
# ---------------------------
app = Flask(__name__)
app.secret_key = "quantum-ml-secret-key-2024"

# ---------------------------
# Load trained model + encoders
# ---------------------------
print("Loading Quantum VQC model...")


vqc_classifier_loaded = joblib.load("vqc.pkl")


encoders = joblib.load("encoders.pkl")
target_encoder = joblib.load("target_encoder.pkl")
# vqc._fit_result = joblib.load("vqc_fit_result.pkl")

encoders = joblib.load("encoders.pkl")

print("Model and encoders loaded successfully")

# ---------------------------
# Mushroom dataset columns
# ---------------------------
columns = [
    "cap-shape", "cap-surface", "cap-color", "bruises", "odor",
    "gill-attachment", "gill-spacing", "gill-size", "gill-color",
    "stalk-shape", "stalk-root", "stalk-surface-above-ring",
    "stalk-surface-below-ring", "stalk-color-above-ring",
    "stalk-color-below-ring", "veil-type", "veil-color", "ring-number",
    "ring-type", "spore-print-color", "population", "habitat"
]

# ---------------------------
# QRAC Encoding (same as training)
# ---------------------------
def qrac_encoding(vec):
    encoded = []
    for i in range(0, len(vec), 3):
        block = vec[i:i+3]
        block = block / (np.linalg.norm(block) + 1e-6)
        encoded.append(block.sum())
    return np.array(encoded)

# ---------------------------
# Prediction function
# ---------------------------
def predict_mushroom(inputs_dict):

    # Extract values in correct column order
    arr = np.array([inputs_dict[col] for col in columns], dtype=str)

    # Encode categorical values
    for i, col in enumerate(columns):
        arr[i] = encoders[col].transform([arr[i]])[0]

    # Convert to integer
    arr = arr.astype(int).reshape(1, -1)

    # Predict using VQC
    pred = vqc_classifier_loaded.predict(arr)

    if isinstance(pred, (list, np.ndarray)):
        pred = pred[0]

    pred = int(pred)

    # Decode label
    predicted_label = target_encoder.inverse_transform([pred])[0]

    if predicted_label == 'e':
        return "🍄 Edible"
    else:
        return "☠ Poisonous"

# ---------------------------
# Routes
# ---------------------------

@app.route("/")
def home():
    return render_template("home.html")


@app.route("/prediction")
def prediction():

    choices = {col: encoders[col].classes_.tolist() for col in columns}

    return render_template(
        "index.html",
        columns=columns,
        choices=choices
    )


@app.route("/predict", methods=["POST"])
def predict():

    user_input = {col: request.form[col] for col in columns}

    result = predict_mushroom(user_input)

    return render_template(
        "result.html",
        result=result,
        inputs=user_input
    )


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/contact", methods=["GET", "POST"])
def contact():

    if request.method == "POST":

        name = request.form.get("name")
        email = request.form.get("email")
        message = request.form.get("message")

        flash(
            "Thank you for your message! We will get back to you soon.",
            "success"
        )

        return redirect(url_for("contact"))

    return render_template("contact.html")


# ---------------------------
# Run Flask
# ---------------------------
if __name__ == "__main__":
    app.run(
        debug=False,
        host="0.0.0.0",
        port=5000
    )