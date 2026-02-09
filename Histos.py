import random

import matplotlib.pyplot as plt
import numpy as np

data = np.random.normal(170, 10, 250)

plt.hist(data, bins=100,color='orange',edgecolor='black',density=True)
plt.title('Basic Data')
plt.xlabel('Value')
plt.ylabel('Frequency')
plt.show()