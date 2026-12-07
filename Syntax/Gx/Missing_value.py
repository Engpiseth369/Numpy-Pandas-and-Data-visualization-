import numpy as np
import pandas as pd

data = pd.DataFrame(np.random.randn(6, 3),columns=["Room A", "Room B ", "Room C"] ,index = ["1", "2", "3", "4", "5", "6"])
print(data)

df = data.reindex(["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15"])
print(df)

print(df["Room A"].isnull())
