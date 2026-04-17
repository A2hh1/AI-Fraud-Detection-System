# AI Fraud Detection System

This project is a machine learning-based fraud detection system with a simple Flask web interface for predicting whether a transaction is fraudulent or normal.

## Project Overview

The system uses a trained fraud detection model to classify transaction input data submitted by the user through a web interface.

The repository includes:
- a Jupyter notebook for model development and experimentation
- a saved trained model
- a Flask application for prediction
- frontend files for user interaction
- sample datasets for training and testing

## Project Structure

AI-Fraud-Detection-System/
├── app.py
├── Fraud_Detection.ipynb
├── Fraud_Data_Test.csv
├── creditcard_training.csv
├── model/
│   └── fraud_detection_model.pkl
├── templates/
│   └── index.html
├── static/
│   └── style.css
├── README.md
└── .gitignore

## Technologies Used
- Python
- Flask
- Jupyter Notebook
- scikit-learn
- pandas
- NumPy
- joblib
- HTML / CSS

## How It Works
1. The model is trained and saved as a .pkl file
2. The Flask app loads the trained model
3. The user enters transaction feature values
4. The system predicts whether the transaction is:
- Fraudulent
- Normal

## How to Run
1. Install dependencies
pip install flask joblib scikit-learn pandas numpy

2. Run the Flask app
python app.py

3. Open in browser
After running the app, open the local URL shown in the terminal.

## Notes
The input must contain the exact number of features expected by the model
The current app is designed for local testing and demonstration
The notebook is included for experimentation and model development