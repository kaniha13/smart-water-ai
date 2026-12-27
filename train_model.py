
import pandas as pd
import joblib

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import StratifiedKFold, cross_val_score, cross_val_predict
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# Load dataset
data = pd.read_csv("water_data.csv")

# Separate input and output
X = data[["rainfall", "temperature", "water_level", "usage"]]
y = data["shortage"]

# Check dataset
print("Total Records:", len(data))
print("\nShortage Distribution:")
print(y.value_counts())

# Create AI model
model = RandomForestClassifier(
    n_estimators=200,
    random_state=42
)

# 3-Fold Cross Validation
cv = StratifiedKFold(
    n_splits=3,
    shuffle=True,
    random_state=42
)

scores = cross_val_score(
    model, X, y, cv=cv, scoring="accuracy"
)

print("\nCross Validation Accuracy:")
print(scores)

print("Average Accuracy:", scores.mean() * 100, "%")

# Prediction evaluation
predictions = cross_val_predict(model, X, y, cv=cv)

print("\nClassification Report:")
print(classification_report(
    y,
    predictions,
    labels=[0, 1],
    target_names=["Low Risk", "High Risk"],
    zero_division=0
))

print("\nConfusion Matrix:")
print(confusion_matrix(y, predictions))

# Train final model using all available data
model.fit(X, y)

# Save model
joblib.dump(model, "water_shortage_model.pkl")

print("\nAI Model Training Completed Successfully!")
