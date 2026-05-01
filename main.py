import pandas as pd
import numpy as np

def generate_energy_data(rows=50000, seed=42):
    np.random.seed(seed)

    data = {
        '3_levels': np.random.choice([1, 2, 3], size=rows, p=[0.4, 0.35, 0.25]),
        '5_levels': np.random.choice([1, 2, 3, 4, 5], size=rows, p=[0.2, 0.25, 0.25, 0.2, 0.1]),
        '7_levels': np.random.choice([1, 2, 3, 4, 5, 6], size=rows, p=[0.15, 0.2, 0.2, 0.2, 0.15, 0.1]),
        'consumption': np.round(np.random.normal(loc=0.5, scale=0.2, size=rows), 3),  # realistic spread
        'temperature': np.round(np.random.normal(loc=-5, scale=5, size=rows), 1),     # e.g. winter temps
        'hour_of_day': np.tile(np.arange(1, 25), rows // 24 + 1)[:rows],
        'day_of_week': np.tile(np.arange(1, 8), rows // 7 + 1)[:rows],
        'day_of_month': np.tile(np.arange(1, 32), rows // 31 + 1)[:rows],
        'month_of_year': np.tile(np.arange(1, 13), rows // 12 + 1)[:rows],
    }

    df = pd.DataFrame(data)

    # Clip values to stay realistic
    df['consumption'] = df['consumption'].clip(lower=0.1, upper=1.5)
    df['temperature'] = df['temperature'].clip(lower=-20, upper=40)

    return df

# Generate and save the data
df = generate_energy_data(50000)
df.to_csv('synthetic_energy_data.csv', index=False)
print("Generated synthetic_energy_data.csv with", len(df), "rows.")
