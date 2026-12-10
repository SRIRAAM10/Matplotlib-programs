import matplotlib.pyplot as plt
x=[1,2,3,4,5]
y1=[100,98,86,96,100]
y2=[100,98,86,96,100]
y3=[100,98,86,96,100]
y4=[100,98,86,96,100]
figures,axes=plt.subplots(2,2)
axes[0,0].bar(x,y1,edgecolor="black")
axes[0,1].plot(x,y2,markerfacecolor="red",marker=".",markersize=10,color="black",markeredgecolor="black")
axes[1,0].scatter(x,y3)
axes[1,1].pie(y4,labels=y4)
plt.show()
