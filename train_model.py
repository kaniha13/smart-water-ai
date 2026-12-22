import pandas as pd
import joblib
from sklearn.ensemble import RandomForestClassifier

# Load dataset
data = pd.read_csv("water_data.csv")

# Separate input and output
X = data[["rainfall", "temperature", "water_level", "usage"]]
y = data["shortage"]

# Create AI model
model = RandomForestClassifier(n_estimators=100, random_state=42)

# Train the model
model.fit(X, y)

# Save the trained model
joblib.dump(model, "water_shortage_model.pkl")

print("AI Model Training Completed Successfully!")