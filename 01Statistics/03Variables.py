import pandas as pd

data = {
    "Age" : [21,22,23],
    "Gender":["Female","Male","Male"],
    "Marks":[82,92,29]
}

df = pd.DataFrame(data)
# print(df.head())

print(df.dtypes)