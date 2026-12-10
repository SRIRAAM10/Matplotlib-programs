import matplotlib.pyplot as plt
import numpy as np
array1=np.array([1,2,3,4])
array2=np.array([10,5,15,20])
##plt.plot(array1,array2,marker=".",markersize=20,markerfacecolor="red",markeredgecolor="black",linestyle="dashed"
##         ,linewidth=3,color="black")
##plt.show()
array3=np.array([8,2,5,10])
styledict={"marker":".","markerfacecolor":"red","markeredgecolor":"black","color":"black","linestyle":"dashed"}
plt.plot(array1,array2,**styledict)
plt.plot(array1,array3,**styledict)
plt.show()
