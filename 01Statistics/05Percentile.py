import pandas as pd
data = [2,2,3,4,5,5,5,6,7,8,8,8,8,8,9,9,10,11,11,12]

# target = 10

# below = len([x for x in data if x < target])
# equal = len([x for x in data if x == target])
# n = len(data)

# percentile_rank = ((below + 0.5 * equal) / n) * 100

# print(percentile_rank)



target = 11

below = len([x for x in data if x < target])
equal = len([x for x in data if x == target])
n = len(data)

percentile_rank = ((below + (0.5)*equal)/n) * 100
print(percentile_rank)


import numpy as np

data = [2,2,3,4,5,5,5,6,7,8,8,8,8,8,9,9,10,11,11,12]
print(len(data))
print("25th Percentile:", np.percentile(data, 25))