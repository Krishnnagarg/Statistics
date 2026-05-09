import pandas as pd

data = [10,20,30,40,50,60]
# data = [12,15,18,20,22,25,30]

df = pd.Series(data)

print(f"Mean :- {df.mean()}")
print(f"Median :- {df.median()}")
print(f"Mode :- {df.mode()}")
print(f"Variance :- {df.var()}")
print("Population Variance :", df.var(ddof=0))
print(f"Standard Deviation :- {df.std()}")
print("Population Std Dev :", df.std(ddof=0))
