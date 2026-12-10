import matplotlib.pyplot as plt
figures,axes=plt.subplots(2,1)
x=[1,2,3,4,5]
y=[3,4,5,6,8]
x1=[4,6,7,8,9]
y1=[29,10,22,11,1]
##axes[0].plot(x,y,marker="o",markersize=1,markerfacecolor="blue",color="green",markeredgecolor="pink")
##axes[0].set_xlabel("xaxis")
##axes[0].set_ylabel("yaxis")
##axes[0].set_title("Axis")
##axes[1].plot(x1,y1,marker="o",markersize=1,color="red",markerfacecolor="blue")
##plt.show()
axes[0].plot(x,y)
plt.show()
