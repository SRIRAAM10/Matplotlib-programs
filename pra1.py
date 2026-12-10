import matplotlib.pyplot as plt
import numpy as np
roll=np.array([1,2,3,4])
marks=np.array([97,98,96,93])
style={"marker":".","markersize":10,"markerfacecolor":"red","markeredgecolor":"black","color":"black"}
plt.xlabel("roll")
plt.ylabel("marks")
plt.plot(roll,marks,**style)

plt.xticks(roll)
plt.tick_params("both",colors="red")
plt.legend()
plt.grid()
plt.show()