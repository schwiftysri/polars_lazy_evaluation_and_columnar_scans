import polars as pl
import numpy as np

np.random.seed(42)
n_rows = 1_000_000

df =  pl.DataFrame({
    "category": np.random.choice(["A", "B", "C"], size=n_rows),
    "id": np.random.randint(0, 100, size=n_rows),
    "value": np.random.uniform(10, 1000, size=n_rows)
})

df.write_csv("large_dataset.csv")
