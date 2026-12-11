import matplotlib.pyplot as plt
import numpy as np
x1=np.array([1,2,3,4])
y1=np.array([100,150,90,125])
y2=np.array([120,130,125,110])
figure,ax=plt.subplots(1,2)
ax[0].plot(x1,y1)
ax[0].set_title("X1,Y1")
ax[0].set_xlabel("X1")
ax[0].set_ylabel("Y1")
ax[1].plot(x1,y2)
ax[1].set_title("X1,Y2")
plt.tight_layout()
plt.show()
