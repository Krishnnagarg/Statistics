import pandas as pd
import matplotlib.pyplot as plt

data = [10,12,14,15,18,20,22,25,100]

df = pd.Series(data)

plt.boxplot(df)
plt.show()