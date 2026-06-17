from fastapi import FastAPI
import joblib
import numpy as np

# Create FastAPI app
app = FastAPI()

# Load trained model
model = joblib.load("saved_model/model.pkl")

# Home route
@app.get("/")
def home():
    return {"message": "House Price Prediction API is running"}

# Prediction route
@app.get("/predict")
def predict(area: float, bedrooms: int, age: int):
    
    # Convert input into array
    input_data = np.array([[area, bedrooms, age]])
    
    # Make prediction
    prediction = model.predict(input_data)
    
    # Return result
    return {"predicted_prices": prediction[0]}
