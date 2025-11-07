from flask import Flask,request,jsonify
import numpy as np
import joblib

app = Flask(__name__)

model = joblib.load("model.pkl")

@app.route('/')
def home():
    return("API is running")

@app.route('/predict',methods=['POST'])
def predict():
    data = request.get_json()
    try:
        features = np.array([[
            data['km_driven'],
            data['fuel'],
            data['seller_type'],
            data['transmission'],
            data['owner'],
            data['Age']
        ]])
        prediction = model.predict(features)[0]
        return jsonify({"preidcted_price":round(prediction,2)})
    except Exception as e:
        return jsonify({"error":str(e)})

if __name__ == "__main__":
    app.run(debug=True)
