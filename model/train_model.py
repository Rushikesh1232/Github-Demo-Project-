import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib

# Load dataset
data = pd.read_csv("data/house_data.csv")

# Features
X = data[["area", "bedrooms", "age"]]

# Target
y = data["price"]

# Model
model = LinearRegression()

# Train model
model.fit(X, y)

# Save model
joblib.dump(model, "saved_model/model.pkl")

print("Model trained and saved successfully!")
