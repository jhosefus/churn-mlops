import json

import joblib

import pandas as pd
from sklearn.linear_model import LinearRegression

df = pd.read_csv("data/ventas.csv")

X, y = df[["publicidad"]], df["ventas"]

modelo = LinearRegression().fit(X, y)
joblib.dump(modelo, "models/modelo.joblib")

metricas = {
    "filas": len(df),
    "intercepto": round(float(modelo.intercept_)),
    "pendiente": round(float(modelo.coef_[0]), 2),
    "r2": round(float(modelo.score(X, y)), 4),
}

with open("models/metricas.json", "w") as f:
    json.dump(metricas, f)

print(metricas)
