import sys 

import numpy as np
import pandas as pd

filas = int(sys.argv[1]) if len(sys.argv) > 1 else 100
rng = np.random.default_rng(42)

publicidad = rng.uniform(1, 50, filas).round(2)
ventas = (20 + 4.5 * publicidad + rng.normal(0, 15, filas)).round(2)

df = pd.DataFrame({
    "publicidad": publicidad,
    "ventas": ventas
}).to_csv("data/ventas.csv", index=False)
