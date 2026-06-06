from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# Load trained model
model = pickle.load(open("mlr.pkl", "rb"))

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/predict', methods=['POST'])
def predict():

    try:
        hours_studied = float(request.form['hours_studied'])
        previous_scores = float(request.form['previous_scores'])
        extracurricular = int(request.form['extracurricular'])
        sleep_hours = float(request.form['sleep_hours'])
        question_papers = float(request.form['question_papers'])

        data = np.array([[
            hours_studied,
            previous_scores,
            extracurricular,
            sleep_hours,
            question_papers
        ]])

        prediction = model.predict(data)[0]

        return render_template(
            "index.html",
            prediction=round(prediction, 2)
        )

    except Exception as e:
        return render_template(
            "index.html",
            prediction=f"Error : {str(e)}"
        )

if __name__ == "__main__":
    app.run(debug=True)