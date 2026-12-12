
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import f1_score, recall_score

# Load dataset
df = pd.read_csv("data/processed/customer_churn_cleaned.csv")

X = df.drop(columns=["customerID", "Churn"])
y = df["Churn"].map({"No": 0, "Yes": 1})

# Identify columns
numeric_features = X.select_dtypes(include=["number"]).columns
categorical_features = X.select_dtypes(include=["object"]).columns

# Preprocessing
preprocessor = ColumnTransformer([
    ("num", Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler())
    ]), numeric_features),

    ("cat", Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("encoder", OneHotEncoder(handle_unknown="ignore"))
    ]), categorical_features)
])

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Models
models = {
    "Logistic Regression": LogisticRegression(max_iter=1000),
    "Random Forest": RandomForestClassifier(
        n_estimators=200,
        random_state=42,
        class_weight="balanced"
    )
}

results = {}

# Train and compare
for name, model in models.items():

    pipeline = Pipeline([
        ("preprocessor", preprocessor),
        ("model", model)
    ])

    pipeline.fit(X_train, y_train)

    predictions = pipeline.predict(X_test)

    f1 = f1_score(y_test, predictions)
    recall = recall_score(y_test, predictions)

    results[name] = {
        "pipeline": pipeline,
        "f1": f1,
        "recall": recall
    }

    print(f"\n{name}")
    print("F1 Score:", round(f1, 4))
    print("Recall:", round(recall, 4))

# Select model using F1 score
best_name = max(
    results,
    key=lambda name: results[name]["f1"]
)

best_model = results[best_name]["pipeline"]

# Save model
joblib.dump(
    best_model,
    "reports/best_churn_model.pkl"
)

print("\nBest Model:", best_name)
print("Model saved successfully!")

# Generate customer predictions
predictions = best_model.predict(X_test)

probabilities = best_model.predict_proba(X_test)[:, 1]

prediction_results = X_test.copy()

prediction_results["Actual_Churn"] = y_test.values
prediction_results["Predicted_Churn"] = predictions
prediction_results["Churn_Probability"] = probabilities

prediction_results["Risk_Level"] = pd.cut(
    probabilities,
    bins=[-0.001, 0.30, 0.60, 1.0],
    labels=["Low Risk", "Medium Risk", "High Risk"]
)

prediction_results.to_csv(
    "reports/customer_churn_predictions.csv",
    index=False
)

print("Customer predictions exported successfully!")
