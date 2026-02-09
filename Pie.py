import matplotlib.pyplot as plt
import numpy as np

y = np.array([35,25,25,15])
labels1 = ['A','B','C','D']
explode = [0.3,0,0.2,0.1]

plt.pie(y,labels= labels1, startangle=45, explode= explode, shadow=True)
plt.legend(loc='upper right', title = 'Labels')
plt.show()