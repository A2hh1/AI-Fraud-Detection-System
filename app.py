from flask import Flask, render_template, request, jsonify
import joblib
import re

app = Flask(__name__)
model = joblib.load('model/fraud_detection_model.pkl')
expected_num_features = 30  # عدّلها حسب عدد ميزات نموذجك

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data_str = request.form['transaction_data'].strip()
        values = re.split(r'[\t, ]+', data_str)
        values = [float(v) for v in values if v.strip() != ""]
        if len(values) != expected_num_features:
            return jsonify({'error': f'Expected {expected_num_features} values, got {len(values)}'})
        prediction = model.predict([values])
        result = "Fraudulent" if prediction[0] == 1 else "Normal"
        return jsonify({'result': result})
    except Exception as e:
        return jsonify({'error': str(e)})

if __name__ == '__main__':
    app.run()
