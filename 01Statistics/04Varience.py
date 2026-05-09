
import pandas as pd

# data = [1,2,2,3,4,5]
data = [10,20,30,40,50]

df = pd.Series(data)

print(df.mean())

print(f"Variance is :- {df.var()}")
print(f"Standard Deviation is :- {df.std()}")
