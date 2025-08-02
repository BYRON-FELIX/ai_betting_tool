import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
from xgboost import XGBClassifier  # ✅ XGBoost import
from training_data import df_features

# Separate features (X) and target label (y)
X = df_features.drop("result", axis=1)
y = df_features["result"]

# Convert labels to numerical format
y = y.map({"H": 0, "D": 1, "A": 2})  # Home Win, Draw, Away Win

# Split data into train and test sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# ✅ Train with XGBoost
model = XGBClassifier(use_label_encoder=False, eval_metric='mlogloss', random_state=42)
model.fit(X_train, y_train)

# Make predictions
y_pred = model.predict(X_test)

# Evaluate
accuracy = accuracy_score(y_test, y_pred)
report = classification_report(y_test, y_pred, target_names=["Home Win", "Draw", "Away Win"])

print("Model Accuracy:", round(accuracy * 100, 2), "%")
print("\nDetailed Classification Report:\n", report)


# Predict on test set
y_pred = model.predict(X_test)

# Evaluate model performance
accuracy = accuracy_score(y_test, y_pred)
report = classification_report(y_test, y_pred, target_names=["Home Win", "Draw", "Away Win"])

print("Model Accuracy:", round(accuracy * 100, 2), "%")
print("\nDetailed Classification Report:\n", report)
import joblib

# Save the trained model to a file
joblib.dump(model, "match_predictor_model.pkl")
