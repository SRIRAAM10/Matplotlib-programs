import matplotlib.pyplot as plt
studyhours1=[0,1,1,2,3,4,5,6,7,7,8]
marks1=[55,60,65,62,68,70,75,78,82,85,87]
studyhours2=[0,2,2,2,3,4,5,6,7,8,9]
marks2=[20,45,46,50,60,75,80,86,90,94,99]
plt.scatter(studyhours1,marks1,color="black",s=200,alpha=0.5,label="English")
plt.scatter(studyhours2,marks2,color="blue",s=200,alpha=0.5,label="Maths")
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.title("Test Score")
plt.legend()
plt.show()
