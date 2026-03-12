🏥 Medical Insurance Cost Predictor
A machine learning web app that predicts medical insurance charges based on personal health and demographic inputs.

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-Web%20App-000000?style=for-the-badge&logo=flask&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-ML%20Model-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)
![Pickle](https://img.shields.io/badge/Model-Pickle%20.pkl-yellow?style=for-the-badge)
![HTML](https://img.shields.io/badge/Frontend-HTML%20%2F%20Jinja2-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

# Overview :-
This project is an end-to-end machine learning application that predicts the medical insurance cost for an individual based on inputs like age, BMI, smoking status, and region. A trained regression model is served through a Flask web app, allowing users to get instant cost estimates via a browser form.

# Key Features :-

🔮 Instant insurance cost prediction from user inputs
🧠 Pre-trained ML model (model.pkl) ready for inference
🌐 Flask web interface — no setup needed for end users
📊 Regression-based prediction trained on real insurance dataset


# Tech Stack :-

| Component      | Technology      |
|----------------|-----------------|
| Web Framework  | Flask           |
| ML Model       | scikit-learn    |
| Model Format   | Pickle (`.pkl`) |
| Frontend       | HTML / Jinja2   |
| Language       | Python 3.x      |
# Project Structure :-
```
Medical-Insurance/
│
├── templates/          # HTML frontend (input form + result page)
├── app.py              # Flask app — loads model and handles predictions
├── model.pkl           # Pre-trained regression model
└── requirements.txt    # Python dependencies
```

# Getting Started :-
```bash
# Clone the repository
git clone https://github.com/Abdeali-Badri/Medical-Insurance.git
cd Medical-Insurance
```

# Install dependencies :-
```bash
pip install -r requirements.txt
```

# Run the app :-
```bash
python app.py
```
Then open ```http://localhost:5000``` in your browser.

# Inputs Used for Prediction :-

1) Age
2) Sex
3) BMI (Body Mass Index)
4) Number of children
5) Smoker (Yes / No)
6) Region


## Author

**Abdeali Badri**
[github.com/Abdeali-Badri](https://github.com/Abdeali-Badri)
