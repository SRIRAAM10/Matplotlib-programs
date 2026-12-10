import matplotlib.pyplot as plt
import numpy as np
classes=["Royal","Rich","Middle","Poor"]
count=np.array([10,2,200,120])
color=["red","gold","blue","black"]
plt.pie(count,labels=classes,colors=color,autopct="%1.0f%%",shadow=True,startangle=180)
plt.title("Classes")
plt.show()
