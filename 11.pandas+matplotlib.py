import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
df=pd.read_csv("students.csv")
####print(df)
kd=df.drop_duplicates()
print(kd)
plt.bar(kd["id"],kd["marks"])
plt.show()

