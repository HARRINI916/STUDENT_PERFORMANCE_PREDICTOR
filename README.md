# 🎓 Student Performance Predictor (ML + OOP Console Project)

A Machine Learning-based console application designed to predict student academic performance, analyze dropout risk, and generate personalized improvement suggestions.

This project demonstrates strong understanding of:
- Object-Oriented Programming (OOP)
- Machine Learning (Regression)
- Data Preprocessing
- Modular Software Architecture
- Git & GitHub Version Control

---

## 🚀 Project Overview

The **Student Performance Predictor** is a console-based ML system that:

✔ Predicts Final Academic Performance Score  
✔ Determines Pass/Fail Status  
✔ Assesses Dropout Risk Level  
✔ Generates Personalized Academic Improvement Suggestions  

The system uses structured student data and applies machine learning techniques to produce actionable academic insights.

---

## 🧠 Machine Learning Approach

- Model Used: `Linear Regression`
- Train/Test Split: 80/20
- Evaluation Metrics:
  - Mean Absolute Error (MAE)
  - R² Score

The model is trained on structured academic performance data and predicts final performance score (0–100 scale).

---

## 🏗 Project Architecture (OOP Based)

    STUDENT_PERFORMANCE_PREDICTOR/
    │
    ├── core/
    │ ├── student.py
    │ ├── dataset_loader.py
    │ ├── preprocessor.py
    │ ├── performance_analyzer.py
    │ └── report_generator.py
    │
    ├── models/
    │ └── performance_model.py
    │
    ├── data/
    │ └── student_data.csv
    │
    ├── main.py
    └── requirements.txt

## 📊 Input Features

The system collects:

- Student Name
- Year
- Department
- SGPA
- CGPA
- Study Hours per Day
- Portal Level Completion (1–4)
- Attendance %
- Assignment Marks (Out of 5)
- Student Mood
- Participation in Class
- Internship Status
- Extra-Curricular Score

---

## 📈 Output Predictions

The system generates:

- 🎯 Predicted Final Performance Score
- ✅ Pass / ❌ Fail Status
- ⚠ Dropout Risk Level (Low / Medium / High)
- 📌 Personalized Improvement Suggestions

---

## 💡 Suggestion Engine

The advisory system provides recommendations based on:

- Low attendance
- Low SGPA/CGPA
- Poor portal completion
- Mood & engagement levels
- Internship status
- Academic imbalance

This transforms the project from just prediction to a student advisory tool.

---

## 🛠 Technologies Used

- Python
- Pandas
- Scikit-learn
- Object-Oriented Programming
- Git & GitHub

---

## ▶️ How to Run

1.Clone the repository:

    git clone https://github.com/HARRINI916/STUDENT_PERFORMANCE_PREDICTOR.git

2.Navigate into the project:

    cd STUDENT_PERFORMANCE_PREDICTOR

3.Install dependencies:

    pip install -r requirements.txt

4.Run the application:

    python main.py

---

## 🎯 Key Learning Outcomes

- Designed modular OOP architecture
- Implemented regression-based ML model
- Applied data preprocessing techniques
- Built rule-based academic advisory system
- Practiced version control using Git

---

## 📌 Future Improvements

- Upgrade to Random Forest / XGBoost
- Add model persistence using joblib
- Add visualization dashboard
- Convert console app to Flask Web App
- Deploy to cloud platform

---

## 👩‍💻 Author

**Harrini D S**  
Machine Learning Engineer
