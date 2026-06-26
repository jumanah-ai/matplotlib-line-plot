import matplotlib.pyplot as plt
import numpy as np
x=np.array([1,2,3,4,5])
y=np.array([5,10,15,20,25])

plt.grid()# helps make plots easier to read by adding reference line
plt.grid(axis='y',
         linewidth=12,
         color='green',# color of grid line
         linestyle='-',)

plt.xticks(x)#make no. of x int
plt.yticks(y)

plt.plot(x,y)
plt.show()