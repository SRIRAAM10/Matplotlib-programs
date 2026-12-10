import matplotlib.pyplot as plt
import numpy as np
roll=np.array([1,2,3,4])
marks=np.array([97,98,96,93])
plt.bar(roll,marks,color="red",edgecolor="black")
plt.xticks(roll)
plt.tick_params("both",colors="red")
plt.show()