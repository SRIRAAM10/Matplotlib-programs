import matplotlib.pyplot as plt
import numpy as np
values=np.random.normal(loc=80,scale=10,size=100)
values=np.clip(values,0,100)
plt.hist(values,bins=10,color="green",edgecolor="black")
plt.show()