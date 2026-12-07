import sys

import joblib
import pandas as pd

modelo = joblib.load("models/modelo.joblib")
publicidad = float(sys.argv[1]) if len(sys.argv) > 1 else 25.0
ventas = modelo.predict(pd.DataFrame({'publicidad': [publicidad]}))[0]

print(f"Modelo: ventas = {modelo.intercept_:.2f} + {modelo.coef_[0]:.2f} * publicidad")
print(f"Con: publicidad = {publicidad:.2f} -> ventas = {ventas:.2f}")