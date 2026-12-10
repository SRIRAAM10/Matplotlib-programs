import matplotlib.pyplot as mp
Class=["Royal","Rich","Middle","Slave"]
nos=[20,100,400,70]
colors=["gold","silver","beige","brown"]
mp.title("Classes")

mp.pie(nos,labels=Class,autopct="%1.0f%%",colors=colors,explode=[0.1,0,0,0],shadow=True,startangle=180)
mp.show()
