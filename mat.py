import matplotlib.pyplot as plt
import numpy as np

xpoints = np.array([1,30,9,16])
ypoints = np.array([3,20,6,40])

font1 = {'family':'DejaVu Sans','color':'blue','size':20}
font2 = {'family':'serif','color':'darkred','size':15}

plt.subplot(3,1,1)

plt.plot(xpoints,'o-.m',ms= 10,mec='m',mfc='k',ls='-.',lw='0.5')
plt.plot(ypoints,'o-.m',ms= 10,mec='c',mfc='k',ls='-.',lw='0.5')

plt.title("Data Graph 1", fontdict=font1,color="black")
plt.xlabel("Data:x1", fontdict=font2, color = "black")
plt.ylabel("Data:y1", fontdict=font2, color = "black")
plt.grid(axis='x',color="purple")

xpoints = np.array([2,25,22,3])
ypoints = np.array([7,15,0,36])

plt.subplot(2,1,2)

plt.plot(xpoints,'o-.m',ms= 10,mec='m',mfc='k',ls='-.',lw='0.5')
plt.plot(ypoints,'o-.m',ms= 10,mec='c',mfc='k',ls='-.',lw='0.5')

plt.title("Data Graph 2", fontdict=font1,color="black")
plt.xlabel("Data:x2", fontdict=font2, color = "black")
plt.ylabel("Data:y2", fontdict=font2, color = "black")
plt.grid(axis='both',color="purple")

plt.show()