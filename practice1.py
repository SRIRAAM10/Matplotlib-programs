import matplotlib.pyplot as plt
import numpy as np
x=np.array([1,2,3,4,5])
y=x*2
plt.plot(x,y,markerfacecolor="red",marker=".",markersize=10,color="black",markeredgecolor="black")
plt.tick_params("both",color="red")
plt.xticks(x)
plt.grid(axis="both")
plt.show()