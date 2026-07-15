from flask import Flask, request, jsonify, send_from_directory
import os

# Initialize Flask app
# Serving static files from the current directory so index.html and style.css work out of the box
app = Flask(__name__, static_folder='.', static_url_path='')

@app.route('/')
def home():
    """Serves the main portfolio HTML page."""
    return send_from_directory('.', 'index.html')

@app.route('/api/predict', methods=['POST'])
def predict():
    """
    This is where your Python backend logic and ML model prediction will go.
    Your HTML/JS frontend can send data to this endpoint.
    """
    try:
        # Get data from the frontend (sent via JavaScript fetch API)
        data = request.json
        
        # --- ML MODEL LOGIC GOES HERE ---
        # Example: 
        # features = preprocess(data)
        # result = my_ml_model.predict(features)
        # --------------------------------
        
        print("Received data from frontend:", data)

        # Mock response to send back to the frontend
        response = {
            "status": "success",
            "message": "F1 Engine Fired Up! Python backend received the data.",
            "received_data": data,
            "prediction": "Your ML model prediction will be returned here!" 
        }
        return jsonify(response)
        
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 400

if __name__ == '__main__':
    print("Starting Python Backend Server on http://localhost:5000 ...")
    app.run(debug=True, port=5000)
