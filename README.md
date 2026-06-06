# 🎓 Student Performance Prediction System

A Machine Learning web application that predicts a student's performance score based on various academic and extracurricular factors. This project uses **Multiple Linear Regression** to analyze student-related attributes and estimate the **Performance Index**.

The model is deployed as a web application using **Flask**, allowing users to enter student details through a user-friendly interface and receive instant predictions.

---

# 📌 Project Overview

Student academic performance is influenced by several factors such as:

- Hours Studied
- Previous Scores
- Extracurricular Activities
- Sleep Hours
- Sample Question Papers Practiced

This project applies **Machine Learning Regression Techniques** to predict a student's overall performance based on these factors.

The system provides:

✅ Data Preprocessing  
✅ Exploratory Data Analysis (EDA)  
✅ Model Training  
✅ Model Evaluation  
✅ Performance Visualization  
✅ Real-Time Prediction through Web Interface

---

# 🎯 Problem Statement

Educational institutions often need to evaluate student performance and identify factors that contribute to academic success.

The goal of this project is to build a Machine Learning model capable of predicting a student's performance score accurately using historical student data.

---

# 🛠️ Technologies Used

### Programming Language
- Python

### Machine Learning
- Scikit-Learn
- Linear Regression

### Data Manipulation
- NumPy
- Pandas

### Data Visualization
- Matplotlib
- Seaborn

### Web Framework
- Flask

### Deployment
- Gunicorn
- Heroku / Render Compatible

---

# 📂 Project Structure

```bash
Student-Performance-Prediction/
│
├── app.py                 # Flask Application
├── index.html             # Frontend User Interface
├── requirements.txt       # Required Libraries
├── Procfile               # Deployment Configuration
├── model.pkl              # Trained Machine Learning Model
├── Student_Performance.csv # Dataset
├── Student_performance_regression.ipynb
│
└── README.md
```

---

# 📊 Dataset Information

The dataset contains information about student academic activities and performance.

### Input Features

| Feature | Description |
|----------|-------------|
| Hours Studied | Number of study hours per day |
| Previous Scores | Previous examination scores |
| Extracurricular Activities | Participation in activities (Yes/No) |
| Sleep Hours | Average sleep hours |
| Sample Question Papers Practiced | Number of papers solved |

### Target Variable

| Variable | Description |
|-----------|-------------|
| Performance Index | Predicted Student Performance Score |

---

# 🔍 Data Preprocessing

The following preprocessing steps were performed:

### 1. Data Loading

```python
df = pd.read_csv("Student_Performance.csv")
```

### 2. Handling Categorical Values

The column:

```text
Extracurricular Activities
```

was converted into numerical values:

```python
Yes → 1
No  → 0
```

### 3. Feature Selection

Input Features:

```python
X = df.iloc[:, :-1]
```

Target Variable:

```python
y = df["Performance Index"]
```

---

# 📈 Exploratory Data Analysis (EDA)

The following analyses were performed:

- Dataset Shape Analysis
- First Five Records Inspection
- Missing Value Detection
- Feature Distribution Analysis
- Correlation Study
- Performance Trend Analysis

---

# 🤖 Machine Learning Model

### Algorithm Used

## Multiple Linear Regression

Linear Regression was selected because:

- Simple and interpretable
- Efficient for numerical prediction tasks
- Performs well on linearly related datasets
- Fast training and prediction

Model Used:

```python
from sklearn.linear_model import LinearRegression

reg = LinearRegression()
reg.fit(X_train, y_train)
```

---

# 🔀 Train-Test Split

Dataset was divided into:

```python
Training Data = 60%
Testing Data  = 40%
```

Code:

```python
train_test_split(
    X,
    y,
    test_size=0.4,
    random_state=42
)
```

---

# 📏 Model Evaluation

The following metrics were used:

### R² Score

Measures how well the model explains the variance in the target variable.

```python
r2_score()
```

### Root Mean Squared Error (RMSE)

Measures prediction error.

```python
root_mean_squared_error()
```

---

# 📉 Visualization

The model performance was visualized using:

### Actual vs Predicted Plot

```python
plt.scatter(y_test, y_pred)
```

This graph helps compare:

- Actual Performance Scores
- Predicted Performance Scores

A closer alignment indicates better model performance.

---

# 🔮 Sample Predictions

Example Predictions:

```python
reg.predict([[8,78,1,8,3]])
```

Input:

| Hours Studied | Previous Score | Extracurricular | Sleep Hours | Papers Practiced |
|--------------|----------------|-----------------|-------------|------------------|
| 8 | 78 | Yes | 8 | 3 |

Output:

```text
Predicted Performance Index
```

---

# 🌐 Web Application

The trained model is integrated into a Flask web application.

### User Workflow

1. Open the website.
2. Enter student details.
3. Click Predict.
4. Receive predicted performance score instantly.

---

# 🧾 Files Description

## app.py

Responsible for:

- Loading trained model
- Handling user requests
- Generating predictions
- Connecting frontend and backend

---

## index.html

Provides:

- User Interface
- Input Forms
- Prediction Display

---

## requirements.txt

Contains all dependencies required for the project.

Example:

```text
Flask
numpy
pandas
scikit-learn
matplotlib
seaborn
gunicorn
```

---

## Procfile

Used for deployment.

Example:

```text
web: gunicorn app:app
```

---

# 🚀 Installation Guide

### Clone Repository

```bash
git clone https://github.com/yourusername/student-performance-prediction.git
```

### Move to Project Folder

```bash
cd student-performance-prediction
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Application

```bash
python app.py
```

---

# ▶️ Usage

After running the application:

```text
http://127.0.0.1:5000/
```

Open the URL in your browser.

Enter:

- Study Hours
- Previous Scores
- Extracurricular Activities
- Sleep Hours
- Sample Papers Practiced

Click:

```text
Predict
```

View the predicted student performance score.

---

# 📊 Project Workflow

```text
Dataset Collection
        ↓
Data Preprocessing
        ↓
Exploratory Data Analysis
        ↓
Feature Engineering
        ↓
Train-Test Split
        ↓
Linear Regression Model
        ↓
Model Evaluation
        ↓
Model Serialization
        ↓
Flask Integration
        ↓
Web Deployment
```

---

# ✨ Key Features

- Interactive Web Interface
- Real-Time Prediction
- Machine Learning Powered
- Data Visualization
- Regression-Based Forecasting
- Deployment Ready
- User Friendly Design

---

# 🎓 Learning Outcomes

Through this project, the following concepts were implemented and understood:

- Data Preprocessing
- Feature Engineering
- Linear Regression
- Model Evaluation Metrics
- Data Visualization
- Flask Development
- Machine Learning Deployment
- End-to-End ML Project Lifecycle

---

# 🔮 Future Enhancements

- Deploy on AWS / Azure / GCP
- Add More Regression Algorithms
- Hyperparameter Optimization
- Student Performance Dashboard
- Historical Prediction Storage
- Authentication System
- Advanced Analytics and Reports

---

# 📚 Libraries Used

- NumPy
- Pandas
- Matplotlib
- Seaborn
- Scikit-Learn
- Flask
- Gunicorn
- Pickle

---

# 👨‍💻 Author

**Your Name**

Machine Learning Enthusiast | Python Developer | Data Science Learner

GitHub: https://github.com/yourusername

---

# ⭐ Conclusion

This project demonstrates the complete Machine Learning workflow, from data preprocessing and exploratory analysis to model training, evaluation, deployment, and real-time prediction. The Student Performance Prediction System provides an effective way to estimate student performance using academic and behavioral factors, making it a practical application of Machine Learning in the education domain.

⭐ If you found this project useful, don't forget to star the repository!
