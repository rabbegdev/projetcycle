import pandas as pd

def analyse_velo():
    data = {
        "vitesse": [15, 18, 22, 20],
        "distance": [1.2, 2.1, 3.5, 4.0],
        "cadence": [70, 75, 80, 85]
    }

    df = pd.DataFrame(data)

    return {
        "vitesse_moyenne": float(df["vitesse"].mean()),
        "distance_totale": float(df["distance"].sum()),
        "cadence_max": int(df["cadence"].max()),
    }