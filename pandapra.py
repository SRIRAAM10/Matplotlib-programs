import matplotlib.pyplot as plt
import pandas as pd
df=pd.read_csv("students.csv")
ddf=df.drop_duplicates()
plt.bar(ddf["id"],ddf["marks"],edgecolor="black",color="green")
plt.show()