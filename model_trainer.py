from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
import pandas as pd
import joblib
import os
import uuid

def train_model(df, target_col, model_name):
    X = df.drop(columns=[target_col])
    y = df[target_col]

    
    if y.dtype == "object" or y.dtype.name == "category":
        y = LabelEncoder().fit_transform(y)

 
    for col in X.columns:
        if X[col].dtype == "object" or X[col].dtype.name == "category":
            X[col] = LabelEncoder().fit_transform(X[col])

    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

   
    if model_name == "Logistic Regression":
        model = LogisticRegression(max_iter=500)
    elif model_name == "Decision Tree":
        model = DecisionTreeClassifier()
    elif model_name == "Random Forest":
        model = RandomForestClassifier()
    else:
        raise ValueError("Unsupported model")

  
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    acc = accuracy_score(y_test, predictions)
    report = classification_report(y_test, predictions, output_dict=True)

   
    os.makedirs("models", exist_ok=True)
    model_id = str(uuid.uuid4())[:8]
    model_path = f"models/{model_name.replace(' ', '_').lower()}_{model_id}.pkl"
    joblib.dump(model, model_path)

    return {"accuracy": acc}, model_path
