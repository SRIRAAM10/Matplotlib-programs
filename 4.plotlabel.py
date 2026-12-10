import matplotlib.pyplot as plt
import numpy as np
array1=np.array([2020,2021,2022,2023])
array2=np.array([3,15,25,22])
array3=np.array([2,5,8,2])
styledict={"marker":".","markerfacecolor":"red","markeredgecolor":"black","color":"black","linestyle":"solid"
           ,"markersize":"20"}
plt.title("Male Characters",fontsize=20,fontweight="bold",fontfamily="SanSerif")
plt.xlabel("Year",color="red")
plt.ylabel("Male Percentage",color="red")
plt.xticks(array1)
plt.tick_params("both",colors="blue")
plt.plot(array1,array2,**styledict)
plt.plot(array1,array3,**styledict)

plt.show()
