"""Week 4 practice: cross-validation, SVM GridSearchCV, joblib save/load."""
from pathlib import Path
import joblib
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split, cross_val_score, GridSearchCV
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, classification_report

BASE = Path(__file__).resolve().parent
MODELS = BASE / "models"
MODELS.mkdir(exist_ok=True)

def main():
    data = load_breast_cancer()
    X_train, X_test, y_train, y_test = train_test_split(
        data.data, data.target, test_size=0.2, random_state=42, stratify=data.target)
    pipeline = Pipeline([("scaler", StandardScaler()), ("svm", SVC())])
    cv_scores = cross_val_score(pipeline, X_train, y_train, cv=5, scoring="accuracy")
    print("5-fold CV accuracy:", cv_scores.round(4))
    print("Mean CV accuracy:", round(cv_scores.mean(), 4))

    params = {"svm__C": [0.1, 1, 10], "svm__kernel": ["linear", "rbf"],
              "svm__gamma": ["scale", "auto"]}
    search = GridSearchCV(pipeline, params, cv=5, scoring="accuracy", n_jobs=-1)
    search.fit(X_train, y_train)
    best_model = search.best_estimator_
    print("Best parameters:", search.best_params_)
    predictions = best_model.predict(X_test)
    print("Test accuracy:", round(accuracy_score(y_test, predictions), 4))
    print(classification_report(y_test, predictions, target_names=data.target_names))

    model_path = MODELS / "best_svm_model.joblib"
    joblib.dump(best_model, model_path)
    loaded_model = joblib.load(model_path)
    sample_prediction = loaded_model.predict(X_test[:3])
    print("Loaded model predictions for 3 new test records:", sample_prediction)
    print("Actual labels:", y_test[:3])
    print("Model saved and loaded successfully:", model_path)

if __name__ == "__main__":
    main()
