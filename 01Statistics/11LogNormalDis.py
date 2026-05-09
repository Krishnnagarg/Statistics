import numpy as np
import matplotlib.pyplot as plt

data = np.random.lognormal(mean=3, sigma=0.5, size=1000)

plt.hist(data, bins=30)
plt.show()