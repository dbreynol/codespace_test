import pandas as pd
import numpy as np

x = np.array([10, 20, 30])
df = pd.DataFrame({"values": x})

print(df)
print("Mean:", df["values"].mean())
