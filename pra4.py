import matplotlib.pyplot as plt
import numpy as np
roll=np.array([101,102,103,104])
marks1=np.array([100,96,100,32])
marks2=np.array([32,68,70,45])
plt.xlabel("roll")
plt.ylabel("marks")
plt.xticks(roll)
plt.scatter(roll,marks1,color="red",s=100,label="marks1")
plt.scatter(roll,marks2,color="blue",s=100,label="marks2")
plt.legend()
plt.show()