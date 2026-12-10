import matplotlib.pyplot as plt
population=[20,400,5000,30,1200]
categories=["Br","Mr","Mc","Ll","sl"]
plt.pie(population,labels=categories,autopct="%1.2f%%")
plt.show()