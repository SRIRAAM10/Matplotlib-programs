import matplotlib.pyplot as plt
x=[100,200,150,125]
y=[1,2,3,4]
z=[230,200,145,200]
plt.scatter(y,x,color="blue",s=100,label="class1")
plt.scatter(y,z,color="green",s=100,label="class2")
plt.legend()
plt.show()