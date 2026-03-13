# House Price Prediction API

This project is a Machine Learning API built using FastAPI that predicts house prices based on input features such as area, number of bedrooms, and house age.

## Project Overview

The model is trained using a Linear Regression algorithm and deployed using FastAPI to provide predictions through an API endpoint.

## Technologies Used

- Python
- FastAPI
- Scikit-learn
- Pandas
- NumPy
- Uvicorn

## Project Structure

house-price-fastapi

data/
house_data.csv

model/
train_model.py

saved_model/
model.pkl

app/
main.py

requirements.txt

README.md


## How to Run the Project

### 1 Install Dependencies

pip install -r requirements.txt

### 2 Train Model

python model/train_model.py

### 3 Run FastAPI Server

uvicorn app.main:app --reload

## API Endpoints

### Home Endpoint

GET /

Returns API status.

### Prediction Endpoint

GET /predict

Example:

http://127.0.0.1:8000/predict?area=2000&bedrooms=4&age=5

Response:

{
 "predicted_price": 560000
}

## API Documentation

FastAPI automatically generates documentation:

http://127.0.0.1:8000/docs
