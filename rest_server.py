from flask import Flask, request, jsonify
import joblib
import numpy as np

app = Flask(__name__)


class ModelWrapper:
    def __init__(self, path='model.pkl'):
        print(f"Loading model from {path}...")
        self.model = joblib.load(path)
        self.version = 'v1.0'
        print("Model loaded for REST server")

    def predict(self, features):
        arr = np.array(features).reshape(1, -1)
        return float(self.model.predict(arr)[0])


model = ModelWrapper()


@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json(force=True)
    features = data.get('features')
    if features is None:
        return jsonify({'error': 'missing features'}), 400
    try:
        pred = model.predict(features)
        return jsonify({'prediction': pred, 'model_version': model.version})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)
