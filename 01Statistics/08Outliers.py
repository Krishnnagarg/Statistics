import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# dataset define
dataset = [11,10,12,14,12,15,14,13,15,102,12,14,17,10,107,10,13,12,14,12,108,12,11,14,13,15,10,15,12,10,14,13,15,10]
# dataset = [10,12,14,15,18,20,22,25,100]

df = pd.Series(dataset)
# print(df)

# plt.hist(df)
# plt.show()

# 1.

# outliers = []
# def detect_outliers(data):
#     threshold = 3 
#     mean = np.mean(data)
#     std = np.std(data)
#     for i in data:
#         z_score = (i - mean) / std
#         if np.abs(z_score) > threshold:
#             outliers.append(i)
            
#     return outliers

# detect_outliers(dataset)
# print(outliers)        

# 2.

dataset = sorted(dataset)
q1,q3 = np.percentile(dataset, [25,75])
print(q1,q3)

iqr = q3 - q1
print(iqr)

# find the lower and upper bound
lower_bound = q1 - (1.5* iqr)
upper_bound = q3 + (1.5* iqr)
print(lower_bound)
print(upper_bound)
        
outliers = []
for value in dataset:
    if value < lower_bound or value > upper_bound:
        outliers.append(value)
        
        
print(f"Outliers :- {outliers}")
        
        
